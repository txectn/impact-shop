from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from accounts.core.exceptions import ResourceOwnershipError
from accounts.core.registry import PROVIDERS
from accounts.core.validators import (
    validate_city,
    validate_country_code,
    validate_country_phone_number,
    validate_e164_phone_number,
    validate_postal_code,
    validate_region,
)
from accounts.models import Address, Profile


class AuthSerializer(serializers.Serializer):
    provider = serializers.ChoiceField(choices=list(PROVIDERS.keys()))
    token = serializers.CharField(
        write_only=True,
        trim_whitespace=False,
        max_length=8192,
    )


class RefreshSerializer(serializers.Serializer):
    refresh_token = serializers.CharField(
        write_only=True,
        trim_whitespace=False,
        max_length=8192,
    )


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = [
            "id",
            "label",
            "recipient_name",
            "phone_number",
            "address_line1",
            "address_line2",
            "city",
            "region",
            "postal_code",
            "country",
            "is_default_shipping",
            "is_default_billing",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_city(self, value):
        try:
            return validate_city(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.messages) from exc

    def validate_region(self, value):
        try:
            return validate_region(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.messages) from exc

    def validate_country(self, value):
        try:
            return validate_country_code(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.messages) from exc

    def validate(self, attrs):
        attrs = super().validate(attrs)
        errors = {}
        country = attrs.get(
            "country",
            getattr(self.instance, "country", None),
        )

        if self.instance is None or "phone_number" in attrs or "country" in attrs:
            phone_number = attrs.get(
                "phone_number",
                getattr(self.instance, "phone_number", None),
            )
            if country and phone_number is not None:
                try:
                    attrs["phone_number"] = validate_country_phone_number(
                        phone_number,
                        country,
                    )
                except DjangoValidationError as exc:
                    errors["phone_number"] = exc.messages

        if self.instance is None or "postal_code" in attrs or "country" in attrs:
            postal_code = attrs.get(
                "postal_code",
                getattr(self.instance, "postal_code", None),
            )
            if country and postal_code is not None:
                try:
                    attrs["postal_code"] = validate_postal_code(
                        postal_code,
                        country,
                    )
                except DjangoValidationError as exc:
                    errors["postal_code"] = exc.messages

        if errors:
            raise serializers.ValidationError(errors)
        return attrs

    def update(self, instance, validated_data):
        request = self.context.get("request")
        if (
            request is not None
            and request.user.is_authenticated
            and instance.profile.user_id != request.user.pk
        ):
            raise ResourceOwnershipError()
        return super().update(instance, validated_data)


class ProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        source="user.email",
        read_only=True,
        allow_null=True,
    )
    is_verified = serializers.BooleanField(
        source="user.is_verified",
        read_only=True,
    )
    class Meta:
        model = Profile
        fields = [
            "id",
            "email",
            "is_verified",
            "first_name",
            "last_name",
            "phone_number",
            "profile_image",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "email",
            "is_verified",
            "created_at",
            "updated_at",
        ]

    def validate_phone_number(self, value):
        try:
            return validate_e164_phone_number(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.messages) from exc

    def update(self, instance, validated_data):
        request = self.context.get("request")
        if (
            request is not None
            and request.user.is_authenticated
            and instance.user_id != request.user.pk
        ):
            raise ResourceOwnershipError()
        profile = super().update(instance, validated_data)
        changed_user_fields = []
        for field in ("first_name", "last_name"):
            value = getattr(profile, field)
            if getattr(profile.user, field) != value:
                setattr(profile.user, field, value)
                changed_user_fields.append(field)
        if changed_user_fields:
            changed_user_fields.append("updated_at")
            profile.user.save(update_fields=changed_user_fields)
        return profile
