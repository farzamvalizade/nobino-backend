from datetime import datetime, timedelta

from django.db import models, transaction
from django.utils import timezone

from nobino.bakeries.models import (
    Bakery,
    BakeryBread,
    Oven,
    OvenBread,
    WorkingHour,
)

from .models import (
    Order,
    OrderItem,
    OrderProduction,
    OrderStatus,
)

ACTIVE_ORDER_STATUSES = [
    OrderStatus.PENDING,
    OrderStatus.APPROVED,
]


class OrderServiceError(Exception):
    pass


def _is_bakery_open_at(
    *,
    bakery,
    current_datetime,
):
    current_time = current_datetime.time()
    weekday = current_datetime.weekday()

    return WorkingHour.objects.filter(
        bakery=bakery,
        weekday=weekday,
        start_time__lte=current_time,
        end_time__gte=current_time,
        is_active=True,
    ).exists()


def _check_daily_capacity(
    *,
    bakery_bread,
    requested_quantity,
    date,
):
    used_quantity = 0

    productions = OrderProduction.objects.filter(
        order_item__order__bakery=bakery_bread.bakery,
        order_item__bread=bakery_bread.bread,
        order_item__order__status__in=ACTIVE_ORDER_STATUSES,
        scheduled_at__date=date,
    )

    used_quantity = sum(production.quantity for production in productions)

    remaining = bakery_bread.daily_capacity - used_quantity

    if requested_quantity > remaining:
        raise OrderServiceError(
            f"Only {remaining} " f"{bakery_bread.bread.name} " "remaining for today."
        )


def _get_available_ovens(
    *,
    bakery,
    bread,
):
    return list(
        Oven.objects.filter(
            bakery=bakery,
            is_active=True,
            bread_configs__bread=bread,
        )
        .distinct()
        .order_by(
            "duration_minutes",
            "id",
        )
    )


def _schedule_bread(
    *,
    order_item,
    bakery,
    bread,
    quantity,
    start_time,
):
    ovens = _get_available_ovens(
        bakery=bakery,
        bread=bread,
    )

    if not ovens:
        raise OrderServiceError(f"No oven is available for " f"{bread.name}.")

    remaining_quantity = quantity
    latest_pickup = start_time

    # We try to fill the earliest available slots.
    while remaining_quantity > 0:

        best_slot = None

        for oven in ovens:

            slot = _find_next_oven_slot(
                oven=oven,
                bread=bread,
                start_time=start_time,
            )

            if slot is None:
                continue

            if best_slot is None or slot["scheduled_at"] < best_slot["scheduled_at"]:
                best_slot = {
                    **slot,
                    "oven": oven,
                }

        if best_slot is None:
            raise OrderServiceError(
                f"Could not find an available " f"oven slot for {bread.name}."
            )

        oven = best_slot["oven"]

        amount = min(
            remaining_quantity,
            best_slot["remaining_capacity"],
        )

        OrderProduction.objects.create(
            order_item=order_item,
            oven=oven,
            scheduled_at=best_slot["scheduled_at"],
            quantity=amount,
        )

        pickup_time = best_slot["scheduled_at"] + timedelta(
            minutes=oven.duration_minutes
        )

        if pickup_time > latest_pickup:
            latest_pickup = pickup_time

        remaining_quantity -= amount

        # Next search starts after this slot.
        start_time = best_slot["scheduled_at"] + timedelta(
            minutes=oven.duration_minutes
        )

    return latest_pickup


def _find_next_oven_slot(
    *,
    oven,
    bread,
    start_time,
):
    """
    Find the earliest production slot for this oven.
    """

    working_hours = WorkingHour.objects.filter(
        bakery=oven.bakery,
        weekday=start_time.weekday(),
        is_active=True,
    ).order_by("start_time")

    if not working_hours:
        return None

    for working_hour in working_hours:

        shift_start = timezone.make_aware(
            datetime.combine(
                start_time.date(),
                working_hour.start_time,
            ),
            timezone.get_current_timezone(),
        )

        shift_end = timezone.make_aware(
            datetime.combine(
                start_time.date(),
                working_hour.end_time,
            ),
            timezone.get_current_timezone(),
        )

        # If this shift already ended.
        if shift_end <= start_time:
            continue

        candidate = max(
            shift_start,
            start_time,
        )

        # If we're already inside the shift,
        # don't put the order into an oven that
        # has already started baking.
        if candidate == shift_start and start_time > shift_start:
            candidate = _next_slot(
                shift_start,
                start_time,
                oven.duration_minutes,
            )

        # If candidate is exactly the shift start,
        # that's a valid slot.
        if candidate < shift_start:
            candidate = shift_start

        # Align candidate with the oven's schedule.
        if candidate > shift_start:
            candidate = _next_slot(
                shift_start,
                candidate,
                oven.duration_minutes,
            )

        if candidate >= shift_end:
            continue

        # -------------------------------------------------
        # Check existing production at this slot
        # -------------------------------------------------

        used_capacity = (
            OrderProduction.objects.filter(
                oven=oven,
                scheduled_at=candidate,
                order_item__order__status__in=(ACTIVE_ORDER_STATUSES),
            ).aggregate(total=models.Sum("quantity"))["total"]
            or 0
        )

        if used_capacity < oven.capacity:
            return {
                "scheduled_at": candidate,
                "remaining_capacity": (oven.capacity - used_capacity),
            }

    return None


def _next_slot(
    shift_start,
    current_time,
    duration_minutes,
):
    elapsed = (current_time - shift_start).total_seconds()

    duration_seconds = duration_minutes * 60

    slots = int(elapsed // duration_seconds) + 1

    return shift_start + timedelta(seconds=slots * duration_seconds)


def create_order(
    *,
    buyer,
    bakery,
    items,
):
    """
    Create an order while safely handling:

    - bakery availability
    - working hours
    - bread availability
    - daily capacity
    - oven capacity
    - oven duration
    - next available production slots
    - concurrent orders
    """

    with transaction.atomic():

        # -------------------------------------------------
        # 1. Lock bakery
        # -------------------------------------------------

        bakery = Bakery.objects.select_for_update().get(pk=bakery.pk)

        if not bakery.is_active:
            raise OrderServiceError("This bakery is currently unavailable.")

        # -------------------------------------------------
        # 2. Current time
        # -------------------------------------------------

        now = timezone.localtime()

        # -------------------------------------------------
        # 3. Check bakery working hours
        # -------------------------------------------------

        if not _is_bakery_open_at(
            bakery=bakery,
            current_datetime=now,
        ):
            raise OrderServiceError("This bakery is currently closed.")

        # -------------------------------------------------
        # 4. Validate all requested breads
        # -------------------------------------------------

        validated_items = []

        for item in items:
            bakery_bread = (
                BakeryBread.objects.select_for_update()
                .select_related("bread")
                .get(
                    pk=item["bread"].pk,
                    bakery=bakery,
                )
            )

            quantity = item["quantity"]

            if not bakery_bread.is_available:
                raise OrderServiceError(
                    f"{bakery_bread.bread.name} " "is currently unavailable."
                )

            if quantity <= 0:
                raise OrderServiceError("Quantity must be greater than zero.")

            validated_items.append(
                {
                    "bakery_bread": bakery_bread,
                    "quantity": quantity,
                }
            )

        # -------------------------------------------------
        # 5. Check daily capacity
        # -------------------------------------------------

        for item in validated_items:
            _check_daily_capacity(
                bakery_bread=item["bakery_bread"],
                requested_quantity=item["quantity"],
                date=now.date(),
            )

        # -------------------------------------------------
        # 6. Create order
        # -------------------------------------------------

        order = Order.objects.create(
            buyer=buyer,
            bakery=bakery,
            status=OrderStatus.PENDING,
            pickup_at=now,
        )

        latest_pickup = now

        # -------------------------------------------------
        # 7. Schedule every requested bread
        # -------------------------------------------------

        for item in validated_items:

            bakery_bread = item["bakery_bread"]
            quantity = item["quantity"]

            order_item = OrderItem.objects.create(
                order=order,
                bread=bakery_bread.bread,
                quantity=quantity,
                unit_price=bakery_bread.price,
            )

            pickup_time = _schedule_bread(
                order_item=order_item,
                bakery=bakery,
                bread=bakery_bread.bread,
                quantity=quantity,
                start_time=now,
            )

            if pickup_time > latest_pickup:
                latest_pickup = pickup_time

        # -------------------------------------------------
        # 8. Set final pickup time
        # -------------------------------------------------

        order.pickup_at = latest_pickup

        order.save(
            update_fields=[
                "pickup_at",
                "updated_at",
            ]
        )

        return order
