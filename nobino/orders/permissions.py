from rest_framework.permissions import BasePermission
from nobino.orders.models import OrderStatus


class IsOrderOwner(BasePermission):
    message = "You can only access your own orders."

    def has_object_permission(self, request, view, obj):
        return obj.buyer == request.user


class CanCancelOrder(BasePermission):

    message = "This order cannot be canceled."

    def has_object_permission(self, request, view, obj):

        if obj.buyer != request.user:
            return False

        if request.method != "POST":
            return True

        return obj.status == OrderStatus.PREPARING
