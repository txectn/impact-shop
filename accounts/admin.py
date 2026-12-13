from django.contrib import admin
from django.contrib.auth.admin import (
    GroupAdmin as DjangoGroupAdmin,
    UserAdmin as DjangoUserAdmin,
)
from django.contrib.auth.models import Group
from unfold.admin import ModelAdmin
from unfold.forms import (
    AdminPasswordChangeForm,
    UserChangeForm as UnfoldUserChangeForm,
    UserCreationForm as UnfoldUserCreationForm,
)

from accounts.models import Address, Profile, User


class CustomUserChangeForm(UnfoldUserChangeForm):
    class Meta(UnfoldUserChangeForm.Meta):
        model = User
        fields = "__all__"


class CustomUserCreationForm(UnfoldUserCreationForm):
    class Meta(UnfoldUserCreationForm.Meta):
        model = User
        fields = ("email",)


if admin.site.is_registered(Group):
    admin.site.unregister(Group)


@admin.register(Group)
class CustomGroupAdmin(DjangoGroupAdmin, ModelAdmin):
    pass


@admin.register(User)
class CustomUserAdmin(DjangoUserAdmin, ModelAdmin):
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm
    change_password_form = AdminPasswordChangeForm
    ordering = ("email",)

    list_display = (
        "email",
        "first_name",
        "last_name",
        "is_verified",
        "is_staff",
        "is_active",
    )

    search_fields = (
        "email",
        "provider_uid",
        "first_name",
        "last_name",
    )

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name")}),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "is_verified",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        ("Provider identity", {"fields": ("provider_uid", "token_version")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
        ("Record timestamps", {"fields": ("created_at", "updated_at")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "password1",
                    "password2",
                    "is_staff",
                    "is_superuser",
                ),
            },
        ),
    )

    readonly_fields = ("created_at", "updated_at", "token_version")


@admin.register(Profile)
class ProfileAdmin(ModelAdmin):
    list_display = ("user", "first_name", "last_name", "phone_number")

    search_fields = (
        "user__email",
        "first_name",
        "last_name",
        "phone_number",
    )

    readonly_fields = ("created_at", "updated_at")


@admin.register(Address)
class AddressAdmin(ModelAdmin):
    list_display = (
        "label",
        "recipient_name",
        "city",
        "country",
        "is_default_shipping",
        "is_default_billing",
    )

    list_filter = ("country", "is_default_shipping", "is_default_billing")

    search_fields = (
        "profile__user__email",
        "recipient_name",
        "address_line1",
    )

    readonly_fields = ("created_at", "updated_at")