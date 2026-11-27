import re

from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator

PERSIAN_ARABIC_TO_ENGLISH = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


def to_english_digits(value: str) -> str:
    """Convert Persian and Arabic numerals to English digits."""
    return value.translate(PERSIAN_ARABIC_TO_ENGLISH)


def normalize_ir_mobile(value: str | None) -> str:
    """
    Normalize an Iranian mobile phone number to E.164 format (+989XXXXXXXXX).

    Accepted input formats:
    - 09123456789
    - 989123456789
    - +989123456789
    - 9123456789
    """

    if not value:
        return ""

    # Convert to string and sanitize Persian/Arabic digits
    value = to_english_digits(str(value).strip())

    # Remove spaces and dashes
    value = re.sub(r"[\s\-]", "", value)

    # Validate and capture local mobile format starting with 9
    match = re.fullmatch(r"^(?:\+98|98|0)?(9\d{9})$", value)
    if not match:
        raise ValidationError("The mobile number entered is not valid.")

    return f"+98{match.group(1)}"


def validate_iranian_mobile(value: str | None) -> None:
    """Validate Iranian mobile number format. Skip validation if empty."""
    if not value:
        return
    normalize_ir_mobile(value)


iran_postal_code_validator = RegexValidator(
    regex=r"^\d{10}$",
    message="Postal code must contain exactly 10 digits.",
)
