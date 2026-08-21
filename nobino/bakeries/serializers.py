from rest_framework import serializers

from .models import (
    Bread,
    Bakery,
    BakeryImage,
    BakeryBread,
    Oven,
    OvenBread,
    WorkingHour,
)


class BreadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bread
        fields = [
            "id",
            "slug",
            "is_active",
        ]


class BakeryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BakeryImage
        fields = [
            "id",
            "image",
            "order",
            "is_active",
        ]


class WorkingHourSerializer(serializers.ModelSerializer):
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


class OvenBreadSerializer(serializers.ModelSerializer):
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


class OvenSerializer(serializers.ModelSerializer):
    bread_configs = OvenBreadSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = Oven
        fields = [
            "id",
            "duration_minutes",
            "capacity",
            "is_active",
            "bread_configs",
        ]


class BakeryBreadSerializer(serializers.ModelSerializer):
    bread_name = serializers.CharField(
        source="bread.name",
        read_only=True,
    )

    bread_slug = serializers.CharField(
        source="bread.slug",
        read_only=True,
    )

    class Meta:
        model = BakeryBread
        fields = [
            "id",
            "bread",
            "bread_name",
            "bread_slug",
            "price",
            "daily_capacity",
            "is_available",
        ]


class BakeryListSerializer(serializers.ModelSerializer):
    is_open = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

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
            "created_at",
            "updated_at",
            "image",
            "is_open",
        ]

    def get_is_open(self, obj):
        return obj.is_open

    def get_image(self, obj):
        image = obj.images.filter(is_active=True).first()
        if not image:
            return None
        request = self.context.get("request")
        if request:
            return request.build_absolute_uri(image.image.url)
        return image.image.url


class BakeryDetailSerializer(serializers.ModelSerializer):
    images = BakeryImageSerializer(many=True, read_only=True)
    breads = serializers.SerializerMethodField()
    ovens = OvenSerializer(many=True, read_only=True)
    working_hours = WorkingHourSerializer(many=True, read_only=True)
    is_open = serializers.SerializerMethodField()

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
            "is_active",  # added missing model field
            "created_at",  # added missing model field
            "updated_at",
            "is_open",
            "images",
            "breads",
            "ovens",
            "working_hours",
        ]

    def get_is_open(self, obj):
        return obj.is_open

    def get_breads(self, obj):
        configs = obj.bread_configs.filter(is_available=True)
        return BakeryBreadSerializer(
            configs,
            many=True,
            context=self.context,
        ).data
