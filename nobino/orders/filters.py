import django_filters

from .models import Order


class OrderFilter(django_filters.FilterSet):
    status = django_filters.CharFilter(
        field_name="status",
        lookup_expr="iexact",
    )

    bakery = django_filters.NumberFilter(
        field_name="bakery_id",
    )

    class Meta:
        model = Order
        fields = [
            "status",
            "bakery",
        ]
