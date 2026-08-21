import django_filters

from .models import Bakery


class BakeryFilter(django_filters.FilterSet):
    province = django_filters.CharFilter(
        field_name="province",
        lookup_expr="iexact",
    )

    city = django_filters.CharFilter(
        field_name="city",
        lookup_expr="iexact",
    )

    neighborhood = django_filters.CharFilter(
        field_name="neighborhood",
        lookup_expr="iexact",
    )

    bread = django_filters.CharFilter(
        method="filter_bread",
    )

    is_open = django_filters.BooleanFilter(
        method="filter_is_open",
    )

    class Meta:
        model = Bakery
        fields = [
            "province",
            "city",
            "neighborhood",
            "bread",
            "is_open",
        ]

    def filter_bread(self, queryset, name, value):
        return queryset.filter(
            bread_configs__bread__slug=value,
            bread_configs__is_available=True,
        ).distinct()

    def filter_is_open(self, queryset, name, value):
        if value is True:
            return [bakery for bakery in queryset if bakery.is_open]

        if value is False:
            return [bakery for bakery in queryset if not bakery.is_open]

        return queryset
