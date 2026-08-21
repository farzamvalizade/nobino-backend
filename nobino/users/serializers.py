from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class CustomRegisterSerializer(serializers.Serializer):
    """
    Registration serializer.

    Every new user is automatically a buyer.
    """

    first_name = serializers.CharField(
        max_length=100,
        required=True,
    )

    last_name = serializers.CharField(
        max_length=100,
        required=True,
    )

    phone_number = serializers.CharField(
        max_length=20,
        required=True,
    )

    password1 = serializers.CharField(write_only=True, required=True)
    password2 = serializers.CharField(write_only=True, required=True)

    def validate_phone_number(self, value):
        value = value.strip()

        if User.objects.filter(phone_number=value).exists():
            raise serializers.ValidationError("کاربر با این شماره تلفن وجود دارد.")

        return value

    def validate(self, attrs):
        if attrs["password1"] != attrs["password2"]:
            raise serializers.ValidationError({"password2": "Passwords do not match."})
        return attrs

    def get_cleaned_data(self):
        return {
            "first_name": self.validated_data.get("first_name"),
            "last_name": self.validated_data.get("last_name"),
            "phone_number": self.validated_data.get("phone_number"),
            "password1": self.validated_data.get("password1"),
            "password2": self.validated_data.get("password2"),
        }

    def save(self, request):
        cleaned_data = self.get_cleaned_data()
        user = User(
            first_name=cleaned_data["first_name"],
            last_name=cleaned_data["last_name"],
            phone_number=cleaned_data["phone_number"],
            role="buyer",
        )

        user.set_password(cleaned_data["password1"])
        user.save()

        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "first_name",
            "last_name",
            "phone_number",
            "role",
            "province",
            "city",
            "neighborhood",
        ]
        read_only_fields = [
            "id",
            "role",
        ]


class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "province",
            "city",
            "neighborhood",
        ]

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save(
            update_fields=[
                "first_name",
                "last_name",
                "province",
                "city",
                "neighborhood",
            ]
        )

        return instance
