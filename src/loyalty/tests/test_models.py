import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.utils import DataError

from loyalty.models import CreditEntry, Customer, PrepaidCardIssuance, Purchase

pytestmark = pytest.mark.django_db


def test_phone_number_is_unique():
    Customer.objects.create(phone_number="4185551000")
    with pytest.raises(IntegrityError), transaction.atomic():
        Customer.objects.create(phone_number="4185551000")


def test_phone_number_rejects_non_digit_characters_at_full_clean():
    customer = Customer(phone_number="(418) 555-1000")
    with pytest.raises(ValidationError):
        customer.full_clean()


def test_credit_entry_check_constraint_rejects_card_origin_without_issuance():
    customer = Customer.objects.create(phone_number="4185551000")
    with pytest.raises((IntegrityError, DataError)), transaction.atomic():
        CreditEntry.objects.create(customer=customer, origin=CreditEntry.Origin.CARD)


def test_credit_entry_check_constraint_rejects_reward_origin_with_issuance():
    customer = Customer.objects.create(phone_number="4185551000")
    issuance = PrepaidCardIssuance.objects.create(customer=customer)
    with pytest.raises((IntegrityError, DataError)), transaction.atomic():
        CreditEntry.objects.create(
            customer=customer, origin=CreditEntry.Origin.REWARD, issuance=issuance
        )


def test_purchase_consumed_credit_cannot_be_reused():
    customer = Customer.objects.create(phone_number="4185551000")
    credit = CreditEntry.objects.create(
        customer=customer, origin=CreditEntry.Origin.REWARD
    )
    Purchase.objects.create(customer=customer, consumed_credit=credit)
    with pytest.raises(IntegrityError), transaction.atomic():
        Purchase.objects.create(customer=customer, consumed_credit=credit)
