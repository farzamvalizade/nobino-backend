from django.contrib.auth import get_user_model

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import (
    UserSerializer,
    ProfileUpdateSerializer,
)

User = get_user_model()


class MeAPIView(generics.RetrieveAPIView):
    """
    GET /api/users/me/
    """

    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class ProfileUpdateAPIView(generics.UpdateAPIView):
    """
    PATCH /api/users/me/
    """

    serializer_class = ProfileUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


from .serializers import BuyerRegisterSerializer


class BuyerRegisterAPIView(APIView):
    """
    POST /api/auth/register/

    Register a new user as a buyer.
    """

    permission_classes = [
        AllowAny,
    ]

    def post(self, request):
        serializer = BuyerRegisterSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        user = serializer.save()

        return Response(
            {
                "detail": "User registered successfully.",
                "user": {
                    "id": user.id,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "phone_number": user.phone_number,
                    "role": user.role,
                },
            },
            status=status.HTTP_201_CREATED,
        )
