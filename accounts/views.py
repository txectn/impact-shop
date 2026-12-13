from django.db import transaction
from rest_framework import mixins, status, viewsets
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.core.authService import AuthService
from accounts.core.jwtService import JwtService
from accounts.core.profileService import ProfileService
from accounts.models import Address
from accounts.serializers import (
    AddressSerializer,
    AuthSerializer,
    ProfileSerializer,
    RefreshSerializer,
)


class AuthView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = AuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = AuthService.authenticate(**serializer.validated_data)
        profile = ProfileSerializer(
            result.pop("profile"),
            context={"request": request},
        )
        return Response(
            {
                "profile": profile.data,
                **result,
            },
            status=status.HTTP_200_OK,
        )


class RefreshView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RefreshSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        tokens = JwtService.refresh_access_token(
            serializer.validated_data["refresh_token"],
        )
        return Response(tokens, status=status.HTTP_200_OK)


class LogoutAllView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        JwtService.logout_all(request.user)
        return Response(
            {"detail": "Logged out from all devices."},
            status=status.HTTP_200_OK,
        )


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [JSONParser, FormParser, MultiPartParser]

    def get(self, request):
        profile = ProfileService.get_profile(request.user)
        serializer = ProfileSerializer(
            profile,
            context={"request": request},
        )
        return Response(serializer.data)

    def patch(self, request):
        profile = ProfileService.get_profile(request.user)
        serializer = ProfileSerializer(
            profile,
            data=request.data,
            partial=True,
            context={"request": request},
        )
        serializer.is_valid(raise_exception=True)
        with transaction.atomic():
            profile = serializer.save()
        return Response(
            ProfileSerializer(profile, context={"request": request}).data,
        )


class AddressViewSet(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = AddressSerializer
    permission_classes = [IsAuthenticated]
    queryset = Address.objects.none()

    def get_queryset(self):
        profile = ProfileService.get_profile(self.request.user)
        return Address.objects.filter(profile=profile)

    def perform_create(self, serializer):
        profile = ProfileService.get_profile(self.request.user)
        with transaction.atomic():
            self._clear_previous_defaults(profile, serializer.validated_data)
            serializer.save(profile=profile)

    def perform_update(self, serializer):
        profile = serializer.instance.profile
        with transaction.atomic():
            self._clear_previous_defaults(
                profile,
                serializer.validated_data,
                exclude_pk=serializer.instance.pk,
            )
            serializer.save()

    @staticmethod
    def _clear_previous_defaults(profile, validated_data, exclude_pk=None):
        queryset = Address.objects.filter(profile=profile)
        if exclude_pk is not None:
            queryset = queryset.exclude(pk=exclude_pk)

        if validated_data.get("is_default_shipping"):
            queryset.filter(is_default_shipping=True).update(
                is_default_shipping=False,
            )
        if validated_data.get("is_default_billing"):
            queryset.filter(is_default_billing=True).update(
                is_default_billing=False,
            )
