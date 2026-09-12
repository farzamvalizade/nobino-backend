from django.urls import path

from .views import (
    BecomeSellerAPIView,
    SellerBreadListAPIView,
    SellerBakeryListCreateAPIView,
    SellerBakeryDetailAPIView,
    SellerBakeryImageListCreateAPIView,
    SellerBakeryImageDetailAPIView,
    SellerBakeryBreadListCreateAPIView,
    SellerBakeryBreadDetailAPIView,
    SellerOvenListCreateAPIView,
    SellerOvenDetailAPIView,
    SellerOvenBreadListCreateAPIView,
    SellerOvenBreadDetailAPIView,
    SellerWorkingHourListCreateAPIView,
    SellerWorkingHourDetailAPIView,
    SellerOrderListAPIView,
    SellerOrderDetailAPIView,
    SellerDeliverOrderAPIView,
    SellerCancelOrderAPIView,
)

app_name = "sellers"

urlpatterns = [
    # Become seller
    path(
        "become-seller/",
        BecomeSellerAPIView.as_view(),
        name="become-seller",
    ),
    # Bread types
    path(
        "breads/",
        SellerBreadListAPIView.as_view(),
        name="seller-breads",
    ),
    # Bakeries
    path(
        "bakeries/",
        SellerBakeryListCreateAPIView.as_view(),
        name="seller-bakeries",
    ),
    path(
        "bakeries/<int:pk>/",
        SellerBakeryDetailAPIView.as_view(),
        name="seller-bakery-detail",
    ),
    # Bakery images
    path(
        "bakeries/<int:bakery_id>/images/",
        SellerBakeryImageListCreateAPIView.as_view(),
        name="seller-bakery-images",
    ),
    path(
        "bakeries/<int:bakery_id>/images/<int:pk>/",
        SellerBakeryImageDetailAPIView.as_view(),
        name="seller-bakery-image-detail",
    ),
    # Bakery breads
    path(
        "bakeries/<int:bakery_id>/breads/",
        SellerBakeryBreadListCreateAPIView.as_view(),
        name="seller-bakery-breads",
    ),
    path(
        "bakeries/<int:bakery_id>/breads/<int:pk>/",
        SellerBakeryBreadDetailAPIView.as_view(),
        name="seller-bakery-bread-detail",
    ),
    # Ovens
    path(
        "bakeries/<int:bakery_id>/ovens/",
        SellerOvenListCreateAPIView.as_view(),
        name="seller-ovens",
    ),
    path(
        "bakeries/<int:bakery_id>/ovens/<int:pk>/",
        SellerOvenDetailAPIView.as_view(),
        name="seller-oven-detail",
    ),
    # Oven breads
    path(
        "ovens/<int:oven_id>/breads/",
        SellerOvenBreadListCreateAPIView.as_view(),
        name="seller-oven-breads",
    ),
    path(
        "ovens/<int:oven_id>/breads/<int:pk>/",
        SellerOvenBreadDetailAPIView.as_view(),
        name="seller-oven-bread-detail",
    ),
    # Working hours
    path(
        "bakeries/<int:bakery_id>/working-hours/",
        SellerWorkingHourListCreateAPIView.as_view(),
        name="seller-working-hours",
    ),
    path(
        "bakeries/<int:bakery_id>/working-hours/<int:pk>/",
        SellerWorkingHourDetailAPIView.as_view(),
        name="seller-working-hour-detail",
    ),
    # Orders
    path(
        "orders/",
        SellerOrderListAPIView.as_view(),
        name="seller-orders",
    ),
    path(
        "orders/<int:pk>/",
        SellerOrderDetailAPIView.as_view(),
        name="seller-order-detail",
    ),
    path(
        "orders/<int:pk>/deliver/",
        SellerDeliverOrderAPIView.as_view(),
        name="seller-deliver-order",
    ),
    path(
        "orders/<int:pk>/cancel/",
        SellerCancelOrderAPIView.as_view(),
        name="seller-cancel-order",
    ),
]
