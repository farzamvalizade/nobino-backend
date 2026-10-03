
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics
from rest_framework.filters import OrderingFilter
from rest_framework.filters import SearchFilter
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .filters import BakeryFilter
from .models import Bakery
from .models import Bread
from .serializers import BakeryDetailSerializer
from .serializers import BakeryListSerializer
from .serializers import BreadSerializer

# Create your views here.


class BakeryListAPIView(generics.ListAPIView):
    """
    GET /api/bakeries/

    Supports:

    ?province=Tehran
    ?city=Tehran
    ?neighbourhood=Vanak
    ?bread=sangak
    ?search=sangak
    ?ordering=name
    """

    serializer_class = BakeryListSerializer

    permission_classes = [AllowAny]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = BakeryFilter

    search_fields = [
        "name",
        "province",
        "city",
        "neighborhood",
    ]

    ordering_fields = [
        "name",
        "created_at",
    ]

    ordering = [
        "name",
    ]

    def get_queryset(self):
        return Bakery.objects.filter(is_active=True).prefetch_related(
            "images",
            "working_hours",
        )


class BakeryDetailAPIView(generics.RetrieveAPIView):
    """
    GET /api/bakeries/<id>/
    """

    serializer_class = BakeryDetailSerializer
    permission_classes = [AllowAny]

    lookup_url_kwarg = "pk"

    def get_queryset(self):
        return Bakery.objects.filter(is_active=True).prefetch_related(
            "images",
            "working_hours",
            "ovens",
            "ovens__bread_configs",
            "ovens__bread_configs__bread",
            "bread_configs",
            "bread_configs__bread",
        )


class BreadListAPIView(generics.ListAPIView):
    """
    GET /api/breads/
    """

    serializer_class = BreadSerializer
    permission_classes = [AllowAny]

    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        "name",
        "description",
    ]

    ordering_fields = [
        "name",
    ]

    ordering = [
        "name",
    ]

    def get_queryset(self):
        return Bread.objects.filter(is_active=True)


class BreadDetailAPIView(generics.RetrieveAPIView):
    """
    GET /api/breads/<id>/
    """

    serializer_class = BreadSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Bread.objects.filter(is_active=True)


class ProvinceListAPIView(APIView):
    """
    GET /api/locations/provinces/
    """

    permission_classes = [AllowAny]

    def get(self, request):
        provinces = (
            Bakery.objects.filter(is_active=True)
            .exclude(province="")
            .values_list("province", flat=True)
            .distinct()
            .order_by("province")
        )

        return Response(
            [
                {
                    "name": province,
                }
                for province in provinces
            ],
        )


class CityListAPIView(APIView):
    """
    GET /api/locations/cities/?province=Tehran
    """

    permission_classes = [AllowAny]

    def get(self, request):
        province = request.query_params.get("province")

        if not province:
            return Response(
                {"detail": "province is required."},
                status=400,
            )

        cities = (
            Bakery.objects.filter(
                is_active=True,
                province__iexact=province,
            )
            .exclude(city="")
            .values_list("city", flat=True)
            .distinct()
            .order_by("city")
        )

        return Response(
            [
                {
                    "name": city,
                }
                for city in cities
            ],
        )


class NeighborhoodListAPIView(APIView):
    """
    GET /api/locations/neighbourhoods/
        ?province=Tehran
        &city=Tehran
    """

    permission_classes = [AllowAny]

    def get(self, request):
        province = request.query_params.get("province")
        city = request.query_params.get("city")

        if not province:
            return Response(
                {"detail": "province is required."},
                status=400,
            )

        if not city:
            return Response(
                {"detail": "city is required."},
                status=400,
            )

        neighborhoods = (
            Bakery.objects.filter(
                is_active=True,
                province__iexact=province,
                city__iexact=city,
            )
            .exclude(neighborhood="")
            .values_list(
                "neighborhood",
                flat=True,
            )
            .distinct()
            .order_by("neighborhood")
        )

        return Response(
            [
                {
                    "name": neighborhood,
                }
                for neighborhood in neighborhoods
            ],
        )
