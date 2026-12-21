import re

import phonenumbers
from django.core.exceptions import ValidationError
from phonenumbers import NumberParseException, PhoneNumberFormat

_PHONE_ALLOWED_CHARS_RE = re.compile(r"^[+\d\s\-().]+$")
_COUNTRY_CODE_RE = re.compile(r"^[A-Z]{2}$")
_PLACE_ALLOWED_CHARS = set(" '-.,/")
_GENERIC_POSTAL_RE = re.compile(r"^[A-Z0-9][A-Z0-9 \-]{1,18}[A-Z0-9]$")

_POSTAL_CODE_PATTERNS = {
    "AT": re.compile(r"^\d{4}$"),
    "AU": re.compile(r"^\d{4}$"),
    "BD": re.compile(r"^\d{4}$"),
    "BE": re.compile(r"^\d{4}$"),
    "CA": re.compile(r"^[A-Z]\d[A-Z][ -]?\d[A-Z]\d$"),
    "CH": re.compile(r"^\d{4}$"),
    "DE": re.compile(r"^\d{5}$"),
    "DK": re.compile(r"^\d{4}$"),
    "ES": re.compile(r"^\d{5}$"),
    "FR": re.compile(r"^\d{5}$"),
    "GB": re.compile(r"^(?:GIR ?0AA|(?:[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}))$"),
    "IN": re.compile(r"^\d{6}$"),
    "IT": re.compile(r"^\d{5}$"),
    "JP": re.compile(r"^\d{3}-?\d{4}$"),
    "MY": re.compile(r"^\d{5}$"),
    "NL": re.compile(r"^\d{4}\s?[A-Z]{2}$"),
    "NO": re.compile(r"^\d{4}$"),
    "PK": re.compile(r"^\d{5}$"),
    "SG": re.compile(r"^\d{6}$"),
    "US": re.compile(r"^\d{5}(?:-\d{4})?$"),
}


def _clean_phone_input(value: str) -> str:
    """Strip whitespace and reject non-phone characters such as letters."""
    if not isinstance(value, str):
        raise ValidationError("Enter a valid phone number.")

    cleaned = value.strip()
    if cleaned and not _PHONE_ALLOWED_CHARS_RE.fullmatch(cleaned):
        raise ValidationError(
            "Phone number may contain only digits, '+', spaces, '-', and parentheses."
        )
    return cleaned


def _validate_place_name(value: str, field_label: str, *, allow_blank: bool) -> str:
    """Validate and trim a city or region name containing at least one letter."""
    if not isinstance(value, str):
        raise ValidationError(f"Enter a valid {field_label}.")

    cleaned = value.strip()
    if not cleaned:
        if allow_blank:
            return ""
        raise ValidationError(f"{field_label.capitalize()} cannot be blank.")

    if len(cleaned) > 100:
        raise ValidationError(
            f"{field_label.capitalize()} must be 100 characters or fewer."
        )

    if not any(ch.isalpha() for ch in cleaned) or not all(
        ch.isalpha() or ch.isdigit() or ch in _PLACE_ALLOWED_CHARS
        for ch in cleaned
    ):
        raise ValidationError(f"Enter a valid {field_label} name.")

    return cleaned


def validate_city(value: str) -> str:
    """Validate a required city name."""
    return _validate_place_name(value, "city", allow_blank=False)


def validate_region(value: str) -> str:
    """Validate an optional region/state/division name."""
    return _validate_place_name(value, "region", allow_blank=True)


def validate_country_code(value: str) -> str:
    """Validate an uppercase ISO 3166-1 alpha-2 country code supported by phonenumbers."""
    if (
        not isinstance(value, str)
        or not _COUNTRY_CODE_RE.fullmatch(value)
        or value not in phonenumbers.SUPPORTED_REGIONS
    ):
        raise ValidationError(
            "Use a valid two-letter uppercase ISO 3166-1 country code."
        )
    return value


def validate_postal_code(value: str, country: str) -> str:
    """Validate postal code formatting against the specified ISO country code."""
    validate_country_code(country)
    if not isinstance(value, str):
        raise ValidationError("Enter a valid postal code.")

    cleaned = value.strip()
    if not cleaned:
        raise ValidationError("Postal code cannot be blank.")
    if len(cleaned) > 20:
        raise ValidationError("Postal code must be 20 characters or fewer.")

    candidate = cleaned.upper()
    pattern = _POSTAL_CODE_PATTERNS.get(country)
    if pattern is not None:
        if not pattern.fullmatch(candidate):
            raise ValidationError(
                f"Enter a valid postal code for country '{country}'."
            )
        return candidate

    if not (_GENERIC_POSTAL_RE.fullmatch(candidate) and any(ch.isdigit() for ch in candidate)):
        raise ValidationError(
            f"Enter a valid postal code for country '{country}'."
        )
    return candidate


def validate_e164_phone_number(value: str) -> str:
    """Validate a non-blank international E.164 phone number and return E.164 format."""
    cleaned = _clean_phone_input(value)
    if not cleaned:
        return ""

    if not cleaned.startswith("+"):
        raise ValidationError(
            "Phone number must be in international E.164 format (for example, +8801711000000)."
        )

    try:
        parsed = phonenumbers.parse(cleaned, None)
    except NumberParseException as exc:
        raise ValidationError("Enter a valid international E.164 phone number.") from exc

    if not (
        phonenumbers.is_possible_number(parsed)
        and phonenumbers.is_valid_number(parsed)
    ):
        raise ValidationError("Enter a valid international E.164 phone number.")

    return phonenumbers.format_number(parsed, PhoneNumberFormat.E164)


def validate_country_phone_number(value: str, country: str) -> str:
    """Validate that a phone number is real and matches the specified ISO country code."""
    validate_country_code(country)
    cleaned = _clean_phone_input(value)
    if not cleaned:
        raise ValidationError("Enter a valid phone number.")

    try:
        parsed = phonenumbers.parse(cleaned, country)
    except NumberParseException as exc:
        raise ValidationError(
            f"Enter a valid phone number for country '{country}'."
        ) from exc

    if not (
        phonenumbers.is_possible_number(parsed)
        and phonenumbers.is_valid_number(parsed)
        and phonenumbers.is_valid_number_for_region(parsed, country)
    ):
        raise ValidationError(
            f"Enter a valid phone number for country '{country}'."
        )

    return phonenumbers.format_number(parsed, PhoneNumberFormat.E164)
