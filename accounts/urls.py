from django.urls import include, path
from rest_framework.routers import DefaultRouter

from accounts.views import (
    AddressViewSet,
    AuthView,
    LogoutAllView,
    ProfileView,
    RefreshView,
)

router = DefaultRouter()
router.register(
    "account/addresses",
    AddressViewSet,
    basename="account-address",
)

urlpatterns = [
    path("auth/", AuthView.as_view(), name="auth"),
    path("auth/refresh/", RefreshView.as_view(), name="auth-refresh"),
    path("auth/logout-all/", LogoutAllView.as_view(), name="auth-logout-all"),
    path("account/profile/", ProfileView.as_view(), name="account-profile"),
    path("", include(router.urls)),
]
