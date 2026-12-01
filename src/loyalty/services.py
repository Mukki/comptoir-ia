"""Business rules for the loyalty program. Views call into this module only;
no business rule belongs in views.py, forms.py or a template."""

import re
from dataclasses import dataclass
from datetime import datetime

from django.db import transaction

from loyalty.models import CreditEntry, Customer, PrepaidCardIssuance, Purchase

STAMPS_PER_REWARD = 10
DEFAULT_PREPAID_CARD_CREDITS = 11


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


@dataclass(frozen=True)
class StampPurchaseResult:
    purchase: Purchase
    reward_granted: CreditEntry | None


def register_stamp_purchase(
    customer: Customer, *, served_at: datetime | None = None
) -> StampPurchaseResult:
    """Record a purchase paid for normally (not funded by a credit). Every
    STAMPS_PER_REWARD-th such purchase grants one banked reward credit
    (ADR 0002): the reward is available immediately, not auto-redeemed."""
    with transaction.atomic():
        # select_for_update() is a no-op on SQLite and has no effect there,
        # but serializes concurrent stamp counting on backends that support it.
        Customer.objects.select_for_update().get(pk=customer.pk)
        extra = {"served_at": served_at} if served_at is not None else {}
        purchase = Purchase.objects.create(customer=customer, **extra)
        stamp_count = Purchase.objects.filter(
            customer=customer, consumed_credit__isnull=True
        ).count()
        reward_granted = None
        if stamp_count % STAMPS_PER_REWARD == 0:
            reward_granted = CreditEntry.objects.create(
                customer=customer, origin=CreditEntry.Origin.REWARD
            )
        return StampPurchaseResult(purchase=purchase, reward_granted=reward_granted)


def issue_prepaid_card(
    customer: Customer, *, credits_included: int = DEFAULT_PREPAID_CARD_CREDITS
) -> PrepaidCardIssuance:
    """Sell a prepaid card: credits_included coffees already paid for,
    tracked as one issuance so usage can be reported per card (ADR 0001)."""
    with transaction.atomic():
        issuance = PrepaidCardIssuance.objects.create(
            customer=customer, credits_included=credits_included
        )
        CreditEntry.objects.bulk_create(
            CreditEntry(
                customer=customer, origin=CreditEntry.Origin.CARD, issuance=issuance
            )
            for _ in range(credits_included)
        )
        return issuance
