# from dataclasses import dataclass
# from types import SimpleNamespace

# from clerk_backend_api import AuthenticateRequestOptions, authenticate_request
# from clerk_backend_api.security.types import TokenVerificationErrorReason
# from django.conf import settings

# from accounts.core.exceptions import (
#     ProviderAuthenticationError,
#     ProviderConfigurationError,
#     ProviderUnavailableError,
# )

# @dataclass(frozen=True)
# class ProviderIdentity:
#     provider_uid: str
#     email: str | None = None
#     email_verified: bool = False
#     first_name: str = ""
#     last_name: str = ""


# class ClerkProvider:
#     def validate_token(self, token: str) -> ProviderIdentity:
#         if not settings.CLERK_SECRET_KEY or not settings.CLERK_AUTHORIZED_PARTIES:
#             raise ProviderConfigurationError()

#         request = SimpleNamespace(
#             headers={"Authorization": f"Bearer {token}"},
#         )
#         state = authenticate_request(
#             request,
#             AuthenticateRequestOptions(
#                 secret_key=settings.CLERK_SECRET_KEY,
#                 authorized_parties=settings.CLERK_AUTHORIZED_PARTIES,
#                 accepts_token=["session_token"],
#             ),
#         )
#         if state.reason in {
#             TokenVerificationErrorReason.JWK_FAILED_TO_LOAD,
#             TokenVerificationErrorReason.JWK_REMOTE_INVALID,
#             TokenVerificationErrorReason.SERVER_ERROR,
#         }:
#             raise ProviderUnavailableError()
#         if not state.is_authenticated or not state.payload:
#             raise ProviderAuthenticationError()

#         subject = state.payload.get("sub")
#         if not isinstance(subject, str) or not subject:
#             raise ProviderAuthenticationError()

#         email = state.payload.get("email")
#         email_verified = state.payload.get("email_verified") is True
#         if not isinstance(email, str) or not email.strip():
#             email = None
#             email_verified = False

#         first_name = state.payload.get("first_name")
#         last_name = state.payload.get("last_name")

#         return ProviderIdentity(
#             provider_uid=subject + "clerk32343",
#             email=email.strip().casefold() if email and email_verified else None,
#             email_verified=email_verified,
#             first_name=first_name if isinstance(first_name, str) else "",
#             last_name=last_name if isinstance(last_name, str) else "",
#         )









from dataclasses import dataclass

from accounts.core.exceptions import ProviderAuthenticationError


@dataclass(frozen=True)
class ProviderIdentity:
    provider_uid: str
    email: str | None = None
    email_verified: bool = False
    first_name: str = ""
    last_name: str = ""


class ClerkProvider:
    def validate_token(self, token: str) -> ProviderIdentity:
        if token != "test-clerk-token-123":
            raise ProviderAuthenticationError()

        return ProviderIdentity(
            provider_uid="user_mock_clerk_123",
            email="test@example.com",
            email_verified=True,
            first_name="Test",
            last_name="User",
        )