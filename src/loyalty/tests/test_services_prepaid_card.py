import pytest

from loyalty.models import CreditEntry
from loyalty.services import find_or_create_customer, issue_prepaid_card

pytestmark = pytest.mark.django_db


def test_issue_prepaid_card_creates_eleven_card_credits():
    customer, _ = find_or_create_customer("4185551000")
    issuance = issue_prepaid_card(customer)
    credits = CreditEntry.objects.filter(
        customer=customer, origin=CreditEntry.Origin.CARD
    )
    assert credits.count() == 11
    assert all(credit.issuance_id == issuance.pk for credit in credits)


def test_issuance_credits_included_is_stored_not_hardcoded():
    customer, _ = find_or_create_customer("4185551000")
    issuance = issue_prepaid_card(customer, credits_included=5)
    assert issuance.credits_included == 5
    assert CreditEntry.objects.filter(issuance=issuance).count() == 5
