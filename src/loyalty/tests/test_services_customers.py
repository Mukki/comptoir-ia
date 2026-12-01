import pytest

from loyalty.models import Customer
from loyalty.services import find_or_create_customer, normalize_phone_number

pytestmark = pytest.mark.django_db


def test_normalize_phone_strips_non_digits():
    assert normalize_phone_number("(418) 555-1000") == "4185551000"


def test_find_or_create_creates_new_customer_when_no_match():
    customer, created = find_or_create_customer("4185551000", display_name="Alex")
    assert created is True
    assert customer.phone_number == "4185551000"
    assert customer.display_name == "Alex"


def test_find_or_create_matches_differently_formatted_numbers():
    original, _ = find_or_create_customer("4185551000", display_name="Alex")
    found, created = find_or_create_customer(
        "(418) 555-1000", display_name="Someone else"
    )
    assert created is False
    assert found.pk == original.pk
    assert found.display_name == "Alex"


def test_two_customers_can_share_a_display_name():
    first, _ = find_or_create_customer("4185551000", display_name="Tremblay")
    second, _ = find_or_create_customer("4185559999", display_name="Tremblay")
    assert first.pk != second.pk
    assert Customer.objects.filter(display_name="Tremblay").count() == 2
