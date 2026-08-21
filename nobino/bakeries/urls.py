from django.urls import path
from .views import (
    BakeryListAPIView,
    BakeryDetailAPIView,
    BreadListAPIView,
    BreadDetailAPIView,
    ProvinceListAPIView,
    CityListAPIView,
    NeighborhoodListAPIView,
)

app_name = "bakeries"
urlpatterns = [
    path("bakeries/", BakeryListAPIView.as_view(), name="list"),
    path("bakeries/<int:pk>/", BakeryDetailAPIView.as_view(), name="detail"),
    path("breads/", BreadListAPIView.as_view(), name="breads"),
    path("breads/<int:pk>/", BreadDetailAPIView.as_view(), name="bread"),
    path(
        "locations/provinces/",
        ProvinceListAPIView.as_view(),
        name="province-list",
    ),
    path(
        "locations/cities/",
        CityListAPIView.as_view(),
        name="city-list",
    ),
    path(
        "locations/neighbourhoods/",
        NeighborhoodListAPIView.as_view(),
        name="neighbourhood-list",
    ),
]
