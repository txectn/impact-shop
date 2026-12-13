from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from accounts.core.jwtService import JwtService
from accounts.models import Address, Profile


class AccountsAPITests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email="customer@example.com",
            provider_uid="clerk_customer",
        )
        self.profile = Profile.objects.create(
            user=self.user,
            first_name="Customer",
        )
        self.other_user = get_user_model().objects.create_user(
            email="other@example.com",
            provider_uid="clerk_other",
        )
        self.other_profile = Profile.objects.create(user=self.other_user)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {JwtService.create_tokens(self.user)['access_token']}",
        )

    @patch("accounts.core.authService.AuthResolver.resolve")
    def test_auth_endpoint_returns_safe_profile_and_backend_tokens(self, resolve):
        resolve.return_value.validate_token.return_value = SimpleNamespace(
            provider_uid="clerk_new_customer",
            email=None,
            email_verified=False,
            first_name="New",
            last_name="Customer",
        )

        response = self.client.post(
            "/api/auth/",
            {"provider": "clerk", "token": "clerk-session-token"},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["profile"]["first_name"], "New")
        self.assertIn("access_token", response.data)
        self.assertIn("refresh_token", response.data)
        self.assertNotIn("token", response.data)

    def test_profile_update_does_not_allow_email_mass_assignment(self):
        response = self.client.patch(
            "/api/account/profile/",
            {
                "first_name": "Updated",
                "email": "attacker@example.com",
                "is_verified": True,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.user.refresh_from_db()
        self.profile.refresh_from_db()
        self.assertEqual(self.user.email, "customer@example.com")
        self.assertFalse(self.user.is_verified)
        self.assertEqual(self.profile.first_name, "Updated")

    def test_address_endpoints_are_scoped_and_assign_default(self):
        response = self.client.post(
            "/api/account/addresses/",
            {
                "label": "Home",
                "recipient_name": "Customer",
                "phone_number": "555-0100",
                "address_line1": "1 Main Street",
                "city": "Dhaka",
                "postal_code": "1000",
                "country": "BD",
                "is_default_shipping": True,
                "is_default_billing": True,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        address = Address.objects.get(pk=response.data["id"])
        self.assertEqual(address.profile_id, self.profile.pk)

        private_address = Address.objects.create(
            profile=self.other_profile,
            label="Other",
            recipient_name="Other customer",
            phone_number="555-0101",
            address_line1="2 Side Street",
            city="Dhaka",
            postal_code="1001",
            country="BD",
        )
        response = self.client.get(
            f"/api/account/addresses/{private_address.pk}/",
        )
        self.assertEqual(response.status_code, 404)

    def test_second_default_address_replaces_the_first(self):
        first = Address.objects.create(
            profile=self.profile,
            label="Home",
            recipient_name="Customer",
            phone_number="555-0100",
            address_line1="1 Main Street",
            city="Dhaka",
            postal_code="1000",
            country="BD",
            is_default_shipping=True,
        )

        response = self.client.post(
            "/api/account/addresses/",
            {
                "label": "Office",
                "recipient_name": "Customer",
                "phone_number": "555-0100",
                "address_line1": "2 Main Street",
                "city": "Dhaka",
                "postal_code": "1001",
                "country": "BD",
                "is_default_shipping": True,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        first.refresh_from_db()
        self.assertFalse(first.is_default_shipping)

    def test_logout_all_invalidates_access_token_version(self):
        access_token = self.client._credentials["HTTP_AUTHORIZATION"].split()[1]
        response = self.client.post("/api/auth/logout-all/")
        self.assertEqual(response.status_code, 200)

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")
        response = self.client.get("/api/account/profile/")
        self.assertEqual(response.status_code, 401)

    def test_anonymous_user_cannot_list_addresses(self):
        self.client.credentials()

        response = self.client.get("/api/account/addresses/")

        self.assertEqual(response.status_code, 401)
