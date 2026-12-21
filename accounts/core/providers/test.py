from dataclasses import dataclass

from accounts.core.exceptions import ProviderAuthenticationError


@dataclass(frozen=True)
class ProviderIdentity:
    provider_uid: str
    email: str | None = None
    email_verified: bool = False
    first_name: str = ""
    last_name: str = ""


class TestProvider:
    EXPECTED_TOKEN = "test-token-1237"

    def validate_token(self, token: str) -> ProviderIdentity:
        if token != self.EXPECTED_TOKEN:
            raise ProviderAuthenticationError()

        return ProviderIdentity(
            provider_uid="user_mock_123test",
            email="teste@exampele.com",
            email_verified=True,
            first_name="Test",
            last_name="User",
        )
