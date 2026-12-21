from types import SimpleNamespace
from unittest.mock import patch

from clerk_backend_api.security.types import TokenVerificationErrorReason
from django.test import SimpleTestCase, override_settings

from accounts.core.exceptions import (
    ProviderAuthenticationError,
    ProviderConfigurationError,
    ProviderUnavailableError,
)
from accounts.core.providers.clerk import ClerkProvider
from accounts.core.providers.test import TestProvider


class TestProviderTests(SimpleTestCase):
    def test_valid_hardcoded_token_returns_hardcoded_identity(self):
        identity = TestProvider().validate_token("test-token-123")

        self.assertEqual(identity.provider_uid, "user_mock_123test")
        self.assertEqual(identity.email, "test@example.com")
        self.assertTrue(identity.email_verified)
        self.assertEqual(identity.first_name, "Test")
        self.assertEqual(identity.last_name, "User")

    def test_invalid_token_raises_authentication_error(self):
        with self.assertRaises(ProviderAuthenticationError):
            TestProvider().validate_token("wrong-token")


class ClerkProviderTests(SimpleTestCase):
    @override_settings(
        CLERK_SECRET_KEY="",
        CLERK_AUTHORIZED_PARTIES=["http://localhost:3000"],
    )
    def test_missing_secret_key_is_a_configuration_error(self):
        with self.assertRaises(ProviderConfigurationError):
            ClerkProvider().validate_token("session-token")

    @override_settings(
        CLERK_SECRET_KEY="sk_test_example",
        CLERK_AUTHORIZED_PARTIES=["http://localhost:3000"],
    )
    @patch("accounts.core.providers.clerk.authenticate_request")
    def test_only_verified_email_is_returned_for_account_linking(
        self,
        authenticate_request,
    ):
        authenticate_request.return_value = SimpleNamespace(
            is_authenticated=True,
            payload={
                "sub": "user_123",
                "email": " Shopper@Example.COM ",
                "email_verified": True,
                "first_name": "Shopper",
                "last_name": "One",
            },
            reason=None,
        )

        identity = ClerkProvider().validate_token("session-token")

        self.assertEqual(identity.provider_uid, "user_123clerk")
        self.assertEqual(identity.email, "shopper@example.com")
        self.assertTrue(identity.email_verified)
        options = authenticate_request.call_args.args[1]
        self.assertEqual(options.accepts_token, ["session_token"])
        self.assertEqual(
            options.authorized_parties,
            ["http://localhost:3000"],
        )

    @override_settings(
        CLERK_SECRET_KEY="sk_test_example",
        CLERK_AUTHORIZED_PARTIES=["http://localhost:3000"],
    )
    @patch("accounts.core.providers.clerk.authenticate_request")
    def test_unverified_email_is_not_returned_for_linking(
        self,
        authenticate_request,
    ):
        authenticate_request.return_value = SimpleNamespace(
            is_authenticated=True,
            payload={
                "sub": "user_123",
                "email": "unverified@example.com",
                "email_verified": False,
            },
            reason=None,
        )

        identity = ClerkProvider().validate_token("session-token")

        self.assertIsNone(identity.email)
        self.assertFalse(identity.email_verified)

    @override_settings(
        CLERK_SECRET_KEY="sk_test_example",
        CLERK_AUTHORIZED_PARTIES=["http://localhost:3000"],
    )
    @patch("accounts.core.providers.clerk.authenticate_request")
    def test_rejected_clerk_token_raises_authentication_error(
        self,
        authenticate_request,
    ):
        authenticate_request.return_value = SimpleNamespace(
            is_authenticated=False,
            payload=None,
            reason=None,
        )

        with self.assertRaises(ProviderAuthenticationError):
            ClerkProvider().validate_token("invalid-token")

    @override_settings(
        CLERK_SECRET_KEY="sk_test_example",
        CLERK_AUTHORIZED_PARTIES=["http://localhost:3000"],
    )
    @patch("accounts.core.providers.clerk.authenticate_request")
    def test_clerk_jwks_outage_is_reported_as_service_unavailable(
        self,
        authenticate_request,
    ):
        authenticate_request.return_value = SimpleNamespace(
            is_authenticated=False,
            payload=None,
            reason=TokenVerificationErrorReason.SERVER_ERROR,
        )

        with self.assertRaises(ProviderUnavailableError):
            ClerkProvider().validate_token("session-token")
