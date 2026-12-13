from datetime import timedelta
from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

from accounts.core.authService import AuthService
from accounts.core.exceptions import IdentityConflictError, InvalidRefreshToken
from accounts.core.jwtService import CustomJWTAuthentication, JwtService
from accounts.models import Profile


class AuthServiceTests(TestCase):
    @patch("accounts.core.authService.AuthResolver.resolve")
    def test_new_identity_creates_user_and_profile_atomically(self, resolve):
        resolve.return_value.validate_token.return_value = SimpleNamespace(
            provider_uid="clerk_user_new",
            email="new@example.com",
            email_verified=True,
            first_name="New",
            last_name="Customer",
        )

        result = AuthService.authenticate("clerk", "clerk-token")

        user = get_user_model().objects.get(provider_uid="clerk_user_new")
        self.assertEqual(user.email, "new@example.com")
        self.assertFalse(user.has_usable_password())
        self.assertEqual(Profile.objects.get(user=user).first_name, "New")
        self.assertIn("access_token", result)
        self.assertIn("refresh_token", result)

    @patch("accounts.core.authService.AuthResolver.resolve")
    def test_verified_email_links_an_existing_account(self, resolve):
        user = get_user_model().objects.create_user(email="buyer@example.com")
        resolve.return_value.validate_token.return_value = SimpleNamespace(
            provider_uid="clerk_user_existing",
            email="buyer@example.com",
            email_verified=True,
            first_name="",
            last_name="",
        )

        result = AuthService.authenticate("clerk", "clerk-token")

        user.refresh_from_db()
        self.assertEqual(user.provider_uid, "clerk_user_existing")
        self.assertEqual(user.pk, result["profile"].user_id)
        self.assertEqual(Profile.objects.filter(user=user).count(), 1)

    @patch("accounts.core.authService.AuthResolver.resolve")
    def test_conflicting_verified_identity_is_rejected(self, resolve):
        get_user_model().objects.create_user(
            email="buyer@example.com",
            provider_uid="another_clerk_user",
        )
        resolve.return_value.validate_token.return_value = SimpleNamespace(
            provider_uid="clerk_user_conflict",
            email="buyer@example.com",
            email_verified=True,
            first_name="",
            last_name="",
        )

        with self.assertRaises(IdentityConflictError):
            AuthService.authenticate("clerk", "clerk-token")

    @patch("accounts.core.authService.AuthResolver.resolve")
    def test_unverified_email_does_not_link_or_populate_account(self, resolve):
        existing = get_user_model().objects.create_user(
            email="claimed@example.com",
        )
        resolve.return_value.validate_token.return_value = SimpleNamespace(
            provider_uid="clerk_unverified",
            email="claimed@example.com",
            email_verified=False,
            first_name="",
            last_name="",
        )

        result = AuthService.authenticate("clerk", "clerk-token")

        existing.refresh_from_db()
        self.assertIsNone(existing.provider_uid)
        self.assertEqual(result["profile"].user.email, None)
        self.assertNotEqual(result["profile"].user_id, existing.pk)


class JwtServiceTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email="jwt@example.com",
            provider_uid="clerk_jwt",
        )

    def test_refresh_rotates_once_and_preserves_version(self):
        initial = JwtService.create_tokens(self.user)
        initial_payload = RefreshToken(initial["refresh_token"])

        rotated = JwtService.refresh_access_token(initial["refresh_token"])
        rotated_payload = RefreshToken(rotated["refresh_token"])
        access_payload = AccessToken(rotated["access_token"])

        self.assertEqual(
            rotated_payload["token_version"],
            self.user.token_version,
        )
        self.assertEqual(rotated_payload["iat"], initial_payload["iat"])
        self.assertEqual(access_payload["token_version"], self.user.token_version)
        with self.assertRaises(InvalidRefreshToken):
            JwtService.refresh_access_token(initial["refresh_token"])

    def test_absolute_session_expiry_stops_refresh(self):
        tokens = JwtService.create_tokens(self.user)
        refresh_token = RefreshToken(tokens["refresh_token"])
        refresh_token["iat"] = int(
            (timezone.now() - timedelta(days=31)).timestamp()
        )
        refresh_token["exp"] = int(
            (timezone.now() + timedelta(minutes=5)).timestamp()
        )
        JwtService._sync_outstanding_token(refresh_token)

        with self.assertRaises(InvalidRefreshToken):
            JwtService.refresh_access_token(str(refresh_token))

    def test_logout_all_revokes_access_and_refresh_tokens(self):
        tokens = JwtService.create_tokens(self.user)
        JwtService.logout_all(self.user)
        self.user.refresh_from_db()

        self.assertEqual(self.user.token_version, 1)
        self.assertEqual(
            BlacklistedToken.objects.filter(token__user=self.user).count(),
            1,
        )
        with self.assertRaises(InvalidRefreshToken):
            JwtService.refresh_access_token(tokens["refresh_token"])

    def test_access_token_requires_current_token_version(self):
        token = AccessToken(JwtService.create_tokens(self.user)["access_token"])
        del token["token_version"]

        with self.assertRaises(AuthenticationFailed):
            CustomJWTAuthentication().get_user(token)
