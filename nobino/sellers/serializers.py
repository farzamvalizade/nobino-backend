from rest_framework import serializers

from nobino.bakeries.models import (
    Bakery,
    BakeryImage,
    BakeryBread,
    Oven,
    OvenBread,
    WorkingHour,
    Bread,
)

from nobino.orders.models import Order


class SellerBakerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Bakery
        fields = [
            "id",
            "name",
            "province",
            "city",
            "neighborhood",
            "address",
            "latitude",
            "longitude",
            "is_active",
        ]
        read_only_fields = [
            "id",
        ]


class SellerBakeryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BakeryImage
        fields = [
            "id",
            "image",
            "order",
            "is_active",
        ]
        read_only_fields = [
            "id",
        ]


class SellerBakeryBreadSerializer(serializers.ModelSerializer):
    bread_name = serializers.CharField(
        source="bread.name",
        read_only=True,
    )

    class Meta:
        model = BakeryBread
        fields = [
            "id",
            "bread",
            "bread_name",
            "price",
            "daily_capacity",
            "is_available",
        ]
        read_only_fields = [
            "id",
            "bread_name",
        ]


class SellerOvenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Oven
        fields = [
            "id",
            "duration_minutes",
            "capacity",
            "is_active",
        ]
        read_only_fields = [
            "id",
        ]


class SellerOvenBreadSerializer(serializers.ModelSerializer):
    bread_name = serializers.CharField(
        source="bread.name",
        read_only=True,
    )

    class Meta:
        model = OvenBread
        fields = [
            "id",
            "bread",
            "bread_name",
        ]
        read_only_fields = [
            "id",
            "bread_name",
        ]


class SellerWorkingHourSerializer(serializers.ModelSerializer):
    weekday_display = serializers.CharField(
        source="get_weekday_display",
        read_only=True,
    )

    class Meta:
        model = WorkingHour
        fields = [
            "id",
            "weekday",
            "weekday_display",
            "start_time",
            "end_time",
            "is_active",
        ]
        read_only_fields = [
            "id",
            "weekday_display",
        ]


class SellerOrderSerializer(serializers.ModelSerializer):
    buyer_name = serializers.SerializerMethodField()
    buyer_phone = serializers.CharField(
        source="buyer.phone_number",
        read_only=True,
    )

    class Meta:
        model = Order
        fields = [
            "id",
            "code",
            "buyer_name",
            "buyer_phone",
            "status",
            "pickup_at",
            "created_at",
        ]
        read_only_fields = fields

    def get_buyer_name(self, obj):
        return (f"{obj.buyer.first_name} " f"{obj.buyer.last_name}").strip()


class SellerBreadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bread
        fields = [
            "id",
            "name",
            "slug",
        ]
