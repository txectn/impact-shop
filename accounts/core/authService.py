from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction

from accounts.core.exceptions import IdentityConflictError
from accounts.core.jwtService import JwtService
from accounts.core.profileService import ProfileService
from accounts.core.resolver import AuthResolver


class AuthService:
    @classmethod
    def authenticate(cls, provider: str, token: str):
        provider = AuthResolver.resolve(provider)
        identity = provider.validate_token(token)

        with transaction.atomic():
            user = (
                get_user_model()._default_manager.select_for_update()
                .filter(provider_uid=identity.provider_uid)
                .first()
            )
            created = False

            if user is None and identity.email_verified and identity.email:
                user = (
                    get_user_model()._default_manager.select_for_update()
                    .filter(email=identity.email)
                    .first()
                )
                if user is not None:
                    if user.provider_uid not in (None, identity.provider_uid):
                        raise IdentityConflictError()
                    user.provider_uid = identity.provider_uid
                    user.is_verified = True
                    user.save(
                        update_fields=[
                            "provider_uid",
                            "is_verified",
                            "updated_at",
                        ]
                    )

            if user is None:
                try:
                    with transaction.atomic():
                        user = get_user_model()._default_manager.create_user(
                            email=identity.email if identity.email_verified else None,
                            provider_uid=identity.provider_uid,
                            is_verified=identity.email_verified,
                            first_name=identity.first_name,
                            last_name=identity.last_name,
                        )
                    created = True
                except IntegrityError as exc:
                    user = (
                        get_user_model()._default_manager.select_for_update()
                        .filter(provider_uid=identity.provider_uid)
                        .first()
                    )
                    if user is None:
                        raise IdentityConflictError() from exc

            if created:
                profile = ProfileService.create_profile(
                    user,
                    first_name=identity.first_name,
                    last_name=identity.last_name,
                )
            else:
                user = cls._update_verified_identity(user, identity)
                profile = ProfileService.get_profile(user)
                cls._seed_missing_profile_names(profile, identity)

            tokens = JwtService.create_tokens(user)

        return {
            "profile": profile,
            **tokens,
            "is_new_user": created,
        }

    @staticmethod
    def _update_verified_identity(user, identity):
        if not identity.email_verified or not identity.email:
            return user

        email_owner = (
            get_user_model()._default_manager.select_for_update()
            .filter(email=identity.email)
            .exclude(pk=user.pk)
            .first()
        )
        if email_owner is not None:
            raise IdentityConflictError()

        update_fields = []
        if user.email != identity.email:
            user.email = identity.email
            update_fields.append("email")
        if not user.is_verified:
            user.is_verified = True
            update_fields.append("is_verified")
        if update_fields:
            update_fields.append("updated_at")
            user.save(update_fields=update_fields)
        return user

    @staticmethod
    def _seed_missing_profile_names(profile, identity):
        changed_profile_fields = []
        changed_user_fields = []

        if not profile.first_name and identity.first_name:
            profile.first_name = identity.first_name
            changed_profile_fields.append("first_name")
            if not profile.user.first_name:
                profile.user.first_name = identity.first_name
                changed_user_fields.append("first_name")

        if not profile.last_name and identity.last_name:
            profile.last_name = identity.last_name
            changed_profile_fields.append("last_name")
            if not profile.user.last_name:
                profile.user.last_name = identity.last_name
                changed_user_fields.append("last_name")

        if changed_profile_fields:
            changed_profile_fields.append("updated_at")
            profile.save(update_fields=changed_profile_fields)
        if changed_user_fields:
            changed_user_fields.append("updated_at")
            profile.user.save(update_fields=changed_user_fields)
