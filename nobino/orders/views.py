from django.db import transaction

from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from django_filters.rest_framework import DjangoFilterBackend

from nobino.users.permissions import IsBuyer
from nobino.orders.models import OrderStatus

from .models import Order
from .serializers import (
    OrderListSerializer,
    OrderDetailSerializer,
    CreateOrderSerializer,
)
from .filters import OrderFilter
from .permissions import (
    IsOrderOwner,
    CanCancelOrder,
)

# Create your views here.


class OrderListAPIView(generics.ListAPIView):
    """
    GET /api/orders/
    """

    serializer_class = OrderListSerializer

    permission_classes = [
        IsAuthenticated,
        IsBuyer,
    ]

    filter_backends = [
        DjangoFilterBackend,
    ]

    filterset_class = OrderFilter

    def get_queryset(self):
        return (
            Order.objects.filter(buyer=self.request.user)
            .select_related(
                "bakery",
            )
            .prefetch_related(
                "items",
                "items__bread",
            )
            .order_by("-created_at")
        )


class OrderDetailAPIView(generics.RetrieveAPIView):
    """
    GET /api/orders/<id>/
    """

    serializer_class = OrderDetailSerializer

    permission_classes = [
        IsAuthenticated,
        IsBuyer,
        IsOrderOwner,
    ]

    def get_queryset(self):
        return (
            Order.objects.filter(buyer=self.request.user)
            .select_related(
                "bakery",
            )
            .prefetch_related(
                "items",
                "items__bread",
            )
        )


class OrderCreateAPIView(generics.CreateAPIView):
    """
    POST /api/orders/
    """

    serializer_class = CreateOrderSerializer

    permission_classes = [
        IsAuthenticated,
        IsBuyer,
    ]

    @transaction.atomic
    def perform_create(self, serializer):
        from .services import create_order

        create_order(
            buyer=self.request.user,
            bakery=serializer.validated_data["bakery"],
            items=serializer.validated_data["items"],
        )


class OrderCancelAPIView(APIView):
    """
    POST /api/orders/<id>/cancel/
    """

    permission_classes = [
        IsAuthenticated,
        IsBuyer,
        CanCancelOrder,
    ]

    @transaction.atomic
    def post(self, request, pk):

        try:
            order = Order.objects.select_for_update().get(
                pk=pk,
                buyer=request.user,
            )

        except Order.DoesNotExist:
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

        return Response(
            {"detail": "Order canceled successfully."},
            status=status.HTTP_200_OK,
        )
