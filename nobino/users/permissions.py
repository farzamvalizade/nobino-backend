from rest_framework.permissions import BasePermission


class IsBuyer(BasePermission):
    """
    Allows access only to authenticated buyers.
    """

    message = "You must be a buyer to perform this action."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == "buyer"
        )


class IsOwnerOrReadOnly(BasePermission):
    """
    Object-level permission for resources belonging to the user.
    """

    def has_object_permission(self, request, view, obj):
        return obj == request.user
