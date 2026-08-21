from django.urls import path
from .views import MeAPIView, ProfileUpdateAPIView

app_name = "users"
urlpatterns = [
    path("me/", MeAPIView.as_view(), name="me"),
    path("me/update/", ProfileUpdateAPIView.as_view(), name="profile"),
]
