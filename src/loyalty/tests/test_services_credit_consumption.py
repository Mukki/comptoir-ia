from datetime import timedelta

import pytest
from django.utils import timezone

from loyalty.models import CreditEntry
from loyalty.services import (
    NoAvailableCreditError,
    credit_summary,
    find_or_create_customer,
    issue_prepaid_card,
    record_purchase,
    register_stamp_purchase,
)

pytestmark = pytest.mark.django_db


def test_record_purchase_with_credit_consumes_oldest_credit_first():
    customer, _ = find_or_create_customer("4185551000")
    for _ in range(10):
        reward_result = register_stamp_purchase(customer)
    reward_credit = reward_result.reward_granted
    issue_prepaid_card(customer, credits_included=1)

    purchase = record_purchase(customer, use_credit=True)

    assert purchase.consumed_credit_id == reward_credit.pk


def test_raises_when_no_credit_available():
    customer, _ = find_or_create_customer("4185551000")
    with pytest.raises(NoAvailableCreditError):
        record_purchase(customer, use_credit=True)


def test_credit_summary_reports_available_counts_by_origin_and_stamp_progress():
    customer, _ = find_or_create_customer("4185551000")
    for _ in range(3):
        register_stamp_purchase(customer)
    issue_prepaid_card(customer, credits_included=4)

    summary = credit_summary(customer)

    assert summary.available_reward_count == 0
    assert summary.available_card_count == 4
    assert summary.stamp_progress == 3


def test_reward_credit_remains_available_regardless_of_age():
    customer, _ = find_or_create_customer("4185551000")
    for _ in range(10):
        result = register_stamp_purchase(customer)
    old_credit = result.reward_granted
    old_credit.created_at = timezone.now() - timedelta(days=365)
    old_credit.save(update_fields=["created_at"])

    summary = credit_summary(customer)

    assert summary.available_reward_count == 1


def test_fifo_consumes_oldest_credit_regardless_of_origin():
    customer, _ = find_or_create_customer("4185551000")
    issuance = issue_prepaid_card(customer, credits_included=2)  # older
    for _ in range(10):
        register_stamp_purchase(customer)  # reward credit is newer

    purchase = record_purchase(customer, use_credit=True)

    assert purchase.consumed_credit.origin == CreditEntry.Origin.CARD
    remaining_card_credits = CreditEntry.objects.filter(
        issuance=issuance, redeemed_in__isnull=True
    ).count()
    assert remaining_card_credits == 1
    assert credit_summary(customer).available_reward_count == 1
