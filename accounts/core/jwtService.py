from datetime import datetime, timezone as datetime_timezone

from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.settings import api_settings
from rest_framework_simplejwt.token_blacklist.models import (
    BlacklistedToken,
    OutstandingToken,
)
from rest_framework_simplejwt.tokens import RefreshToken

from accounts.core.exceptions import InvalidRefreshToken


class JwtService:
    @staticmethod
    def _sync_outstanding_token(refresh_token):
        expires_at = datetime.fromtimestamp(
            refresh_token["exp"],
            tz=datetime_timezone.utc,
        )
        updated = OutstandingToken.objects.filter(
            jti=refresh_token[api_settings.JTI_CLAIM],
        ).update(
            token=str(refresh_token),
            expires_at=expires_at,
        )
        if updated != 1:
            raise RuntimeError("The issued refresh token was not persisted.")

    @classmethod
    def create_tokens(cls, user):
        refresh_token = RefreshToken.for_user(user)
        refresh_token["token_version"] = user.token_version
        access_token = refresh_token.access_token
        cls._sync_outstanding_token(refresh_token)

        return {
            "access_token": str(access_token),
            "refresh_token": str(refresh_token),
        }

    @classmethod
    def refresh_access_token(cls, raw_refresh_token: str):
        try:
            refresh_token = RefreshToken(raw_refresh_token)
        except TokenError as exc:
            raise InvalidRefreshToken() from exc

        user_id = refresh_token.get(api_settings.USER_ID_CLAIM)
        try:
            user = get_user_model()._default_manager.get(pk=user_id)
        except (get_user_model().DoesNotExist, TypeError, ValueError) as exc:
            raise InvalidRefreshToken() from exc

        token_version = refresh_token.get("token_version")
        original_iat = refresh_token.get("iat")
        if type(token_version) is not int or type(original_iat) is not int:
            raise InvalidRefreshToken()

        with transaction.atomic():
            outstanding_token = (
                OutstandingToken.objects.select_for_update()
                .filter(
                    jti=refresh_token[api_settings.JTI_CLAIM],
                    user=user,
                )
                .first()
            )
            if (
                outstanding_token is None
                or BlacklistedToken.objects.filter(
                    token=outstanding_token,
                ).exists()
                or token_version != user.token_version
            ):
                raise InvalidRefreshToken()

            absolute_expiry = (
                original_iat + settings.SESSION_POLICY.ABSOLUTE_LIFETIME.total_seconds()
            )
            now = timezone.now().timestamp()
            if absolute_expiry <= now:
                raise InvalidRefreshToken()

            rotated_refresh = RefreshToken.for_user(user)
            rotated_refresh["token_version"] = user.token_version
            rotated_refresh["iat"] = original_iat
            rotated_refresh["exp"] = min(
                rotated_refresh["exp"],
                int(absolute_expiry),
            )
            access_token = rotated_refresh.access_token
            cls._sync_outstanding_token(rotated_refresh)
            BlacklistedToken.objects.create(token=outstanding_token)

        return {
            "access_token": str(access_token),
            "refresh_token": str(rotated_refresh),
        }

    @staticmethod
    def logout_all(user):
        with transaction.atomic():
            locked_user = (
                get_user_model()._default_manager.select_for_update().get(pk=user.pk)
            )
            locked_user.token_version += 1
            locked_user.save(update_fields=["token_version", "updated_at"])

            active_token_ids = list(
                OutstandingToken.objects.filter(
                    user=locked_user,
                    expires_at__gt=timezone.now(),
                ).values_list("pk", flat=True)
            )
            already_blacklisted = set(
                BlacklistedToken.objects.filter(
                    token_id__in=active_token_ids,
                ).values_list("token_id", flat=True)
            )
            BlacklistedToken.objects.bulk_create(
                [
                    BlacklistedToken(token_id=token_id)
                    for token_id in active_token_ids
                    if token_id not in already_blacklisted
                ],
                ignore_conflicts=True,
            )

        user.token_version = locked_user.token_version


class CustomJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        user = super().get_user(validated_token)
        token_version = validated_token.get("token_version")
        if type(token_version) is not int or token_version != user.token_version:
            raise AuthenticationFailed(
                "The access token has been revoked.",
                code="token_revoked",
            )
        return user
