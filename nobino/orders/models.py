from django.db import models


class OrderStatus(models.TextChoices):
    PREPARING = "preparing", "در حال آماده‌سازی"
    DELIVERED = "delivered", "تحویل داده شده"
    CANCELED = "canceled", "لغو شده"


class Order(models.Model):
    code = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
    )

    buyer = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name="orders",
    )

    bakery = models.ForeignKey(
        "bakeries.Bakery",
        on_delete=models.PROTECT,
        related_name="orders",
    )

    status = models.CharField(
        max_length=20,
        choices=OrderStatus.choices,
        default=OrderStatus.PREPARING,
    )

    pickup_at = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.code


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    )

    bread = models.ForeignKey(
        "bakeries.Bread",
        on_delete=models.PROTECT,
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.PositiveIntegerField()

    @property
    def total_price(self):
        return self.quantity * self.unit_price


class OrderProduction(models.Model):
    """
    Represents a quantity of bread assigned to
    a specific oven and production slot.
    """

    order_item = models.ForeignKey(
        OrderItem,
        on_delete=models.CASCADE,
        related_name="productions",
    )

    oven = models.ForeignKey(
        "bakeries.Oven",
        on_delete=models.PROTECT,
        related_name="order_productions",
    )

    scheduled_at = models.DateTimeField()

    quantity = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "oven",
                    "scheduled_at",
                ],
                name="unique_oven_production_slot",
            )
        ]

        ordering = [
            "scheduled_at",
        ]
