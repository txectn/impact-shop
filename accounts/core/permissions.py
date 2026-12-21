from rest_framework.permissions import BasePermission

from accounts.core.exceptions import ResourceOwnershipError


class IsAccountResourceOwner(BasePermission):
    """Ensure the authenticated user owns the target Profile or Address."""

    def has_object_permission(self, request, view, obj):
        user = getattr(request, "user", None)
        if not user or not user.is_authenticated:
            return False

        if hasattr(obj, "user_id"):
            if obj.user_id != user.pk:
                raise ResourceOwnershipError()
            return True

        if hasattr(obj, "profile"):
            if obj.profile.user_id != user.pk:
                raise ResourceOwnershipError()
            return True

        raise ResourceOwnershipError()
