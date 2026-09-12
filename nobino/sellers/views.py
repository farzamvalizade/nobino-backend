from django.db import transaction

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from nobino.bakeries.models import (
    Bakery,
    BakeryBread,
    BakeryImage,
    Bread,
    Oven,
    OvenBread,
    WorkingHour,
)
from nobino.orders.models import Order, OrderStatus

from .permissions import IsSeller
from .serializers import (
    SellerBakerySerializer,
    SellerBakeryImageSerializer,
    SellerBakeryBreadSerializer,
    SellerOvenSerializer,
    SellerOvenBreadSerializer,
    SellerWorkingHourSerializer,
    SellerOrderSerializer,
    SellerBreadSerializer,
)


class SellerBakeryListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = SellerBakerySerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return Bakery.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class SellerBakeryDetailAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = SellerBakerySerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return Bakery.objects.filter(owner=self.request.user)


class SellerBakeryImageListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = SellerBakeryImageSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return BakeryImage.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        )

    def perform_create(self, serializer):
        bakery = Bakery.objects.get(
            id=self.kwargs["bakery_id"],
            owner=self.request.user,
        )

        serializer.save(bakery=bakery)


class SellerBakeryImageDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SellerBakeryImageSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return BakeryImage.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        )


class SellerBakeryBreadListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = SellerBakeryBreadSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return BakeryBread.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        ).select_related("bread")

    def perform_create(self, serializer):
        bakery = Bakery.objects.get(
            id=self.kwargs["bakery_id"],
            owner=self.request.user,
        )

        serializer.save(bakery=bakery)


class SellerBakeryBreadDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SellerBakeryBreadSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return BakeryBread.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        )


class SellerBreadListAPIView(generics.ListAPIView):
    serializer_class = SellerBreadSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return Bread.objects.filter(is_active=True)


class SellerOvenListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = SellerOvenSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return Oven.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        )

    def perform_create(self, serializer):
        bakery = Bakery.objects.get(
            id=self.kwargs["bakery_id"],
            owner=self.request.user,
        )

        serializer.save(bakery=bakery)


class SellerOvenDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SellerOvenSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return Oven.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        )


class SellerOvenBreadListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = SellerOvenBreadSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return OvenBread.objects.filter(
            oven__bakery__owner=self.request.user,
            oven_id=self.kwargs["oven_id"],
        ).select_related("bread")

    def perform_create(self, serializer):
        oven = Oven.objects.get(
            id=self.kwargs["oven_id"],
            bakery__owner=self.request.user,
        )

        serializer.save(oven=oven)


class SellerOvenBreadDetailAPIView(generics.RetrieveDestroyAPIView):
    serializer_class = SellerOvenBreadSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return OvenBread.objects.filter(
            oven__bakery__owner=self.request.user,
            oven_id=self.kwargs["oven_id"],
        )


class SellerWorkingHourListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = SellerWorkingHourSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return WorkingHour.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        )

    def perform_create(self, serializer):
        bakery = Bakery.objects.get(
            id=self.kwargs["bakery_id"],
            owner=self.request.user,
        )

        serializer.save(bakery=bakery)


class SellerWorkingHourDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SellerWorkingHourSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return WorkingHour.objects.filter(
            bakery__owner=self.request.user,
            bakery_id=self.kwargs["bakery_id"],
        )


class SellerOrderListAPIView(generics.ListAPIView):
    serializer_class = SellerOrderSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return (
            Order.objects.filter(bakery__owner=self.request.user)
            .select_related(
                "buyer",
                "bakery",
            )
            .prefetch_related(
                "items",
                "items__bread",
            )
            .order_by("-created_at")
        )


class SellerOrderDetailAPIView(generics.RetrieveAPIView):
    serializer_class = SellerOrderSerializer

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    def get_queryset(self):
        return (
            Order.objects.filter(bakery__owner=self.request.user)
            .select_related(
                "buyer",
                "bakery",
            )
            .prefetch_related(
                "items",
                "items__bread",
            )
        )


class SellerDeliverOrderAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    @transaction.atomic
    def post(self, request, pk):
        order = (
            Order.objects.select_for_update()
            .filter(
                pk=pk,
                bakery__owner=request.user,
            )
            .first()
        )

        if order is None:
            return Response(
                {"detail": "Order not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        if order.status != OrderStatus.PREPARING:
            return Response(
                {
                    "detail": (
                        "Only orders that are " "being prepared can be delivered."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        order.status = OrderStatus.DELIVERED

        order.save(
            update_fields=[
                "status",
                "updated_at",
            ]
        )

        return Response(SellerOrderSerializer(order).data)


class SellerCancelOrderAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsSeller,
    ]

    @transaction.atomic
    def post(self, request, pk):
        order = (
            Order.objects.select_for_update()
            .filter(
                pk=pk,
                bakery__owner=request.user,
            )
            .first()
        )

        if order is None:
            return Response(
                {"detail": "Order not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        if order.status != OrderStatus.PREPARING:
            return Response(
                {"detail": ("Only orders that are " "being prepared can be canceled.")},
                status=status.HTTP_400_BAD_REQUEST,
            )

        order.status = OrderStatus.CANCELED

        order.save(
            update_fields=[
                "status",
                "updated_at",
            ]
        )

        return Response(SellerOrderSerializer(order).data)


class BecomeSellerAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
    ]

    @transaction.atomic
    def post(self, request):

        user = request.user

        if user.role == "seller":
            return Response(
                {"detail": "You are already a seller."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user.role = "seller"

        user.save(update_fields=["role"])

        return Response(
            {"detail": "You are now a seller."},
            status=status.HTTP_200_OK,
        )
