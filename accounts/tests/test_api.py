from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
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
                "phone_number": "01711-000000",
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
        self.assertEqual(address.phone_number, "+8801711000000")

        private_address = Address.objects.create(
            profile=self.other_profile,
            label="Other",
            recipient_name="Other customer",
            phone_number="+8801711000001",
            address_line1="2 Side Street",
            city="Dhaka",
            postal_code="1001",
            country="BD",
        )
        list_response = self.client.get("/api/account/addresses/")
        self.assertEqual(list_response.status_code, 200)
        self.assertEqual(
            [item["id"] for item in list_response.data],
            [address.pk],
        )

        response = self.client.get(
            f"/api/account/addresses/{private_address.pk}/",
        )
        self.assertEqual(response.status_code, 403)

    def test_other_users_cannot_read_update_or_delete_addresses(self):
        private_address = Address.objects.create(
            profile=self.other_profile,
            label="Other",
            recipient_name="Other customer",
            phone_number="+8801711000001",
            address_line1="2 Side Street",
            city="Dhaka",
            postal_code="1001",
            country="BD",
        )
        url = f"/api/account/addresses/{private_address.pk}/"

        get_response = self.client.get(url)
        patch_response = self.client.patch(url, {"label": "Changed"}, format="json")
        delete_response = self.client.delete(url)

        self.assertEqual(get_response.status_code, 403)
        self.assertEqual(patch_response.status_code, 403)
        self.assertEqual(delete_response.status_code, 403)
        self.assertTrue(Address.objects.filter(pk=private_address.pk).exists())

    def test_address_cannot_be_reassigned_to_another_users_profile(self):
        address = Address.objects.create(
            profile=self.profile,
            label="Home",
            recipient_name="Customer",
            phone_number="+8801711000000",
            address_line1="1 Main Street",
            city="Dhaka",
            postal_code="1000",
            country="BD",
        )

        response = self.client.patch(
            f"/api/account/addresses/{address.pk}/",
            {"profile": self.other_profile.pk},
            format="json",
        )

        self.assertEqual(response.status_code, 403)
        address.refresh_from_db()
        self.assertEqual(address.profile_id, self.profile.pk)

    def test_address_cannot_be_created_for_another_users_profile(self):
        response = self.client.post(
            "/api/account/addresses/",
            {
                "profile": self.other_profile.pk,
                "label": "Home",
                "recipient_name": "Customer",
                "phone_number": "01711000000",
                "address_line1": "1 Main Street",
                "city": "Dhaka",
                "postal_code": "1000",
                "country": "BD",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 403)
        self.assertFalse(Address.objects.filter(profile=self.other_profile).exists())

    def test_profile_cannot_be_updated_for_another_user(self):
        response = self.client.patch(
            "/api/account/profile/",
            {"user": self.other_user.pk, "first_name": "Changed"},
            format="json",
        )

        self.assertEqual(response.status_code, 403)
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.first_name, "Customer")

    def test_second_default_address_replaces_the_first(self):
        first = Address.objects.create(
            profile=self.profile,
            label="Home",
            recipient_name="Customer",
            phone_number="+8801711000000",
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
                "phone_number": "+8801711000002",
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

    def test_test_provider_authenticates_valid_token_and_rejects_invalid_token(self):
        self.client.credentials()

        bad_response = self.client.post(
            "/api/auth/",
            {"provider": "test", "token": "wrong-token"},
            format="json",
        )
        self.assertEqual(bad_response.status_code, 401)

        good_response = self.client.post(
            "/api/auth/",
            {"provider": "test", "token": "test-token-123"},
            format="json",
        )
        self.assertEqual(good_response.status_code, 200)
        self.assertEqual(good_response.data["profile"]["email"], "test@example.com")
        self.assertTrue(good_response.data["profile"]["is_verified"])
        self.assertIn("access_token", good_response.data)
        self.assertIn("refresh_token", good_response.data)

    def test_profile_phone_number_requires_valid_e164_or_blank(self):
        invalid_inputs = [
            "not-a-phone",
            "01711000000",
            "+8801711abc000",
            "+880000000000",
        ]
        for bad_number in invalid_inputs:
            with self.subTest(phone_number=bad_number):
                response = self.client.patch(
                    "/api/account/profile/",
                    {"phone_number": bad_number},
                    format="json",
                )
                self.assertEqual(response.status_code, 400)
                self.assertIn("phone_number", response.data)

        valid_response = self.client.patch(
            "/api/account/profile/",
            {"phone_number": " +880 1711-000000 "},
            format="json",
        )
        self.assertEqual(valid_response.status_code, 200)
        self.assertEqual(valid_response.data["phone_number"], "+8801711000000")

        clear_response = self.client.patch(
            "/api/account/profile/",
            {"phone_number": ""},
            format="json",
        )
        self.assertEqual(clear_response.status_code, 200)
        self.assertEqual(clear_response.data["phone_number"], "")

    def test_address_phone_number_must_be_real_and_match_country(self):
        bad_payloads = [
            {"phone_number": "bad-number", "country": "BD"},
            {"phone_number": "+8801711abc000", "country": "BD"},
            {"phone_number": "555-0100", "country": "BD"},
            {"phone_number": "+14155552671", "country": "BD"},
            {"phone_number": "+8801711000000", "country": "XX"},
        ]
        for override in bad_payloads:
            with self.subTest(**override):
                payload = {
                    "label": "Home",
                    "recipient_name": "Customer",
                    "address_line1": "1 Main Street",
                    "city": "Dhaka",
                    "postal_code": "1000",
                    **override,
                }
                response = self.client.post(
                    "/api/account/addresses/",
                    payload,
                    format="json",
                )
                self.assertEqual(response.status_code, 400)

        created = self.client.post(
            "/api/account/addresses/",
            {
                "label": "Home",
                "recipient_name": "Customer",
                "phone_number": "01711000000",
                "address_line1": "1 Main Street",
                "city": "Dhaka",
                "postal_code": "1000",
                "country": "BD",
            },
            format="json",
        )
        self.assertEqual(created.status_code, 201)
        self.assertEqual(created.data["phone_number"], "+8801711000000")

        mismatch_country_patch = self.client.patch(
            f"/api/account/addresses/{created.data['id']}/",
            {"country": "US"},
            format="json",
        )
        self.assertEqual(mismatch_country_patch.status_code, 400)
        self.assertIn("phone_number", mismatch_country_patch.data)

        mismatch_phone_patch = self.client.patch(
            f"/api/account/addresses/{created.data['id']}/",
            {"phone_number": "+14155552671"},
            format="json",
        )
        self.assertEqual(mismatch_phone_patch.status_code, 400)
        self.assertIn("phone_number", mismatch_phone_patch.data)

        invalid_address = Address(
            profile=self.profile,
            label="Bad",
            recipient_name="Customer",
            phone_number="+14155552671",
            address_line1="1 Main Street",
            city="Dhaka",
            postal_code="1000",
            country="BD",
        )
        with self.assertRaises(ValidationError):
            invalid_address.full_clean()

    def test_address_city_region_postal_code_and_country_are_validated(self):
        payload = {
            "label": "Home",
            "recipient_name": "Customer",
            "phone_number": "01711000000",
            "address_line1": "1 Main Street",
            "city": "Dhaka",
            "region": "Dhaka",
            "postal_code": "1000",
            "country": "BD",
        }
        invalid_fields = [
            {"city": "123"},
            {"region": "!!!"},
            {"postal_code": "10000"},
            {"country": "bd"},
            {"country": "XX"},
        ]
        for override in invalid_fields:
            with self.subTest(**override):
                response = self.client.post(
                    "/api/account/addresses/",
                    {**payload, **override},
                    format="json",
                )
                self.assertEqual(response.status_code, 400)

        created = self.client.post(
            "/api/account/addresses/",
            {
                **payload,
                "city": " Dhaka ",
                "region": " Dhaka ",
                "postal_code": " 1000 ",
            },
            format="json",
        )
        self.assertEqual(created.status_code, 201)
        address_id = created.data["id"]
        self.assertEqual(created.data["city"], "Dhaka")
        self.assertEqual(created.data["region"], "Dhaka")
        self.assertEqual(created.data["postal_code"], "1000")

        for override in invalid_fields:
            field, value = next(iter(override.items()))
            if field == "country":
                continue
            with self.subTest(patch=override):
                response = self.client.patch(
                    f"/api/account/addresses/{address_id}/",
                    {field: value},
                    format="json",
                )
                self.assertEqual(response.status_code, 400)
