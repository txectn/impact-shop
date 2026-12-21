from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from accounts.core.validators import (
    validate_city,
    validate_country_code,
    validate_country_phone_number,
    validate_e164_phone_number,
    validate_postal_code,
    validate_region,
)

class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email=None, password=None, **extra_fields):
        if email:
            email = self.normalize_email(email).casefold()

        extra_fields.setdefault("username", None)
        user = self.model(email=email, **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, email=None, password=None, **extra_fields):
        if not email:
            raise ValueError("A superuser must have an email address.")
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if not extra_fields["is_staff"]:
            raise ValueError("A superuser must have is_staff=True.")
        if not extra_fields["is_superuser"]:
            raise ValueError("A superuser must have is_superuser=True.")

        return self.create_user(email=email, password=password, **extra_fields)


class User(AbstractUser):
    username = models.CharField(
        max_length=150,
        unique=True,
        blank=True,
        null=True,
    )
    email = models.EmailField(
        unique=True,
        blank=True,
        null=True,
    )
    provider_uid = models.CharField(
        max_length=255,
        unique=True,
        blank=True,
        null=True,
    )
    is_verified = models.BooleanField(default=False)
    token_version = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email or self.username or self.provider_uid or str(self.pk)


class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    phone_number = models.CharField(
        max_length=32,
        blank=True,
        validators=[validate_e164_phone_number],
    )
    profile_image = models.ImageField(
        upload_to="profiles/",
        blank=True,
        null=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile for {self.user}"


class Address(models.Model):
    profile = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
        related_name="addresses",
    )
    label = models.CharField(max_length=50)
    recipient_name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=32)
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, validators=[validate_city])
    region = models.CharField(max_length=100, blank=True, validators=[validate_region])
    postal_code = models.CharField(max_length=20)
    country = models.CharField(
        max_length=2,
        validators=[validate_country_code],
    )
    is_default_shipping = models.BooleanField(default=False)
    is_default_billing = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at", "-pk"]
        indexes = [
            models.Index(
                fields=["profile", "-created_at"],
                name="accounts_addr_prof_created_idx",
            ),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["profile"],
                condition=Q(is_default_shipping=True),
                name="accounts_one_default_shipping",
            ),
            models.UniqueConstraint(
                fields=["profile"],
                condition=Q(is_default_billing=True),
                name="accounts_one_default_billing",
            ),
        ]

    def clean(self):
        super().clean()
        errors = {}
        if self.city:
            try:
                self.city = validate_city(self.city)
            except ValidationError as exc:
                errors["city"] = exc.messages
        if self.region:
            try:
                self.region = validate_region(self.region)
            except ValidationError as exc:
                errors["region"] = exc.messages
        if self.country and self.postal_code:
            try:
                self.postal_code = validate_postal_code(
                    self.postal_code,
                    self.country,
                )
            except ValidationError as exc:
                errors["postal_code"] = exc.messages
        if self.country and self.phone_number:
            try:
                self.phone_number = validate_country_phone_number(
                    self.phone_number,
                    self.country,
                )
            except ValidationError as exc:
                errors["phone_number"] = exc.messages
        if errors:
            raise ValidationError(errors)

    def __str__(self):
        return f"{self.label}: {self.address_line1}, {self.city}"
