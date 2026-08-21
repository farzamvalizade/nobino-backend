from django.contrib.auth import get_user_model

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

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
