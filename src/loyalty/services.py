"""Business rules for the loyalty program. Views call into this module only;
no business rule belongs in views.py, forms.py or a template."""

import re

from loyalty.models import Customer


def normalize_phone_number(raw: str) -> str:
    """Keep digits only, so differently formatted input for the same number
    (spaces, dashes, parentheses) matches the same customer (ADR 0004)."""
    return re.sub(r"\D", "", raw)


def find_or_create_customer(
    phone_number: str, display_name: str = ""
) -> tuple[Customer, bool]:
    """Look up a customer by normalized phone number, creating one if none
    exists yet. If the customer already exists, display_name is ignored:
    a lookup never silently overwrites an existing record."""
    normalized = normalize_phone_number(phone_number)
    return Customer.objects.get_or_create(
        phone_number=normalized, defaults={"display_name": display_name}
    )
