from django.db import transaction
from rest_framework import serializers

from .models import Order, OrderItem
from nobino.bakeries.models import BakeryBread, Bakery


class OrderItemSerializer(serializers.ModelSerializer):
    bread_name = serializers.CharField(
        source="bread.name",
        read_only=True,
    )

    total_price = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = [
            "id",
            "bread",
            "bread_name",
            "quantity",
            "unit_price",
            "total_price",
        ]

        read_only_fields = [
            "unit_price",
            "total_price",
        ]

    def get_total_price(self, obj):
        return obj.quantity * obj.unit_price


class OrderListSerializer(serializers.ModelSerializer):
    bakery_name = serializers.CharField(
        source="bakery.name",
        read_only=True,
    )

    bakery_address = serializers.CharField(
        source="bakery.address",
        read_only=True,
    )

    class Meta:
        model = Order
        fields = [
            "id",
            "code",
            "bakery_name",
            "bakery_address",
            "status",
            "pickup_at",
            "created_at",
        ]


class OrderDetailSerializer(serializers.ModelSerializer):
    bakery_name = serializers.CharField(
        source="bakery.name",
        read_only=True,
    )

    bakery_address = serializers.CharField(
        source="bakery.address",
        read_only=True,
    )

    items = OrderItemSerializer(
        many=True,
        read_only=True,
    )

    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            "id",
            "code",
            "bakery_name",
            "bakery_address",
            "status",
            "pickup_at",
            "items",
            "total_price",
            "created_at",
        ]

    def get_total_price(self, obj):
        return sum(item.quantity * item.unit_price for item in obj.items.all())


class CreateOrderItemSerializer(serializers.Serializer):
    bread = serializers.PrimaryKeyRelatedField(queryset=BakeryBread.objects.all())

    quantity = serializers.IntegerField(min_value=1)


class CreateOrderSerializer(serializers.Serializer):
    bakery = serializers.PrimaryKeyRelatedField(
        queryset=__import__(
            "nobino.bakeries.models", fromlist=["Bakery"]
        ).Bakery.objects.all()
    )

    items = CreateOrderItemSerializer(
        many=True,
        min_length=1,
    )

    def validate(self, attrs):
        bakery = attrs["bakery"]
        items = attrs["items"]

        for item in items:
            bakery_bread = item["bread"]

            if bakery_bread.bakery_id != bakery.id:
                raise serializers.ValidationError(
                    {"items": ("تمام نا‌ن‌ها باید متعلق" "به نانوایی انتخاب شده باشد")}
                )

            if not bakery_bread.is_available:
                raise serializers.ValidationError(
                    {"items": (f"{bakery_bread.bread.name} " "در حال حاضر موجود نیست.")}
                )

        return attrs
