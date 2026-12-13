from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase, override_settings
from django.urls import reverse
from unfold.admin import ModelAdmin

from accounts.admin import (
    CustomGroupAdmin,
    CustomUserAdmin,
    CustomUserChangeForm,
    CustomUserCreationForm,
)
from accounts.models import Address, Profile
from config.settings.apps import UNFOLD


@override_settings(
    STORAGES={
        "default": {
            "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    },
)
class AccountsAdminTests(TestCase):
    def test_account_and_group_models_are_registered_with_unfold(self):
        for model in (get_user_model(), Profile, Address, Group):
            with self.subTest(model=model._meta.label):
                self.assertIn(model, admin.site._registry)
                self.assertIsInstance(admin.site._registry[model], ModelAdmin)

        self.assertIsInstance(
            admin.site._registry[get_user_model()],
            CustomUserAdmin,
        )
        self.assertIsInstance(admin.site._registry[Group], CustomGroupAdmin)
        self.assertIs(CustomUserChangeForm._meta.model, get_user_model())
        self.assertIs(CustomUserCreationForm._meta.model, get_user_model())

    def test_unfold_sidebar_options_and_links_are_valid(self):
        sidebar = UNFOLD["SIDEBAR"]
        self.assertTrue(sidebar["show_search"])
        self.assertTrue(sidebar["show_all_applications"])

        items = {
            item["title"]: item
            for section in sidebar["navigation"]
            for item in section["items"]
        }
        expected = {
            "Dashboard": ("admin:index", "dashboard"),
            "Users": ("admin:accounts_user_changelist", "people"),
            "Profile": ("admin:accounts_profile_changelist", "person"),
            "Addresses": ("admin:accounts_address_changelist", "location_on"),
        }
        for title, (url_name, icon) in expected.items():
            with self.subTest(item=title):
                self.assertEqual(items[title]["link"], reverse(url_name))
                self.assertEqual(items[title]["icon"], icon)

    def test_custom_user_add_and_change_pages_render(self):
        admin_user = get_user_model().objects.create_superuser(
            email="admin@example.com",
            password="Secure-test-password-2026",
        )
        self.client.force_login(admin_user)

        add_response = self.client.get(reverse("admin:accounts_user_add"))
        change_response = self.client.get(
            reverse("admin:accounts_user_change", args=[admin_user.pk]),
        )

        self.assertEqual(add_response.status_code, 200)
        self.assertEqual(change_response.status_code, 200)

    def test_custom_user_add_form_saves_the_custom_user_model(self):
        admin_user = get_user_model().objects.create_superuser(
            email="admin@example.com",
            password="Secure-test-password-2026",
        )
        self.client.force_login(admin_user)

        response = self.client.post(
            reverse("admin:accounts_user_add"),
            {
                "email": "new-customer@example.com",
                "password1": "Test-Admin-Only-Password-9284!",
                "password2": "Test-Admin-Only-Password-9284!",
                "_save": "Save",
            },
        )

        self.assertEqual(response.status_code, 302, response.context)
        created_user = get_user_model().objects.get(
            email="new-customer@example.com",
        )
        self.assertTrue(created_user.has_usable_password())
