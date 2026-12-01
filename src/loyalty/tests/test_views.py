import pytest
from django.urls import reverse

from loyalty.models import CreditEntry, Customer, Purchase
from loyalty.services import (
    find_or_create_customer,
    register_stamp_purchase,
)

pytestmark = pytest.mark.django_db


def test_find_or_create_view_creates_new_customer_and_redirects_to_purchase_screen(
    client,
):
    response = client.post(
        reverse("loyalty:find_or_create_customer"),
        {"phone_number": "4185551000", "display_name": "Alex"},
    )
    customer = Customer.objects.get(phone_number="4185551000")
    assert response.status_code == 302
    assert response["Location"] == reverse(
        "loyalty:record_purchase", kwargs={"customer_id": customer.pk}
    )


def test_find_or_create_view_finds_existing_customer_despite_differently_formatted_phone(
    client,
):
    existing, _ = find_or_create_customer("4185551000", display_name="Alex")
    response = client.post(
        reverse("loyalty:find_or_create_customer"),
        {"phone_number": "(418) 555-1000", "display_name": "Someone else"},
    )
    assert response["Location"] == reverse(
        "loyalty:record_purchase", kwargs={"customer_id": existing.pk}
    )
    assert Customer.objects.count() == 1


def test_stamp_action_creates_purchase_without_consuming_any_credit(client):
    customer, _ = find_or_create_customer("4185551000")
    client.post(
        reverse("loyalty:record_purchase", kwargs={"customer_id": customer.pk}),
        {"action": "stamp"},
    )
    purchase = Purchase.objects.get(customer=customer)
    assert purchase.consumed_credit_id is None


def test_credit_action_consumes_oldest_available_credit(client):
    customer, _ = find_or_create_customer("4185551000")
    for _ in range(10):
        result = register_stamp_purchase(customer)
    reward_credit = result.reward_granted

    client.post(
        reverse("loyalty:record_purchase", kwargs={"customer_id": customer.pk}),
        {"action": "credit"},
    )

    purchase = Purchase.objects.get(consumed_credit=reward_credit)
    assert purchase.customer_id == customer.pk


def test_credit_action_is_rejected_server_side_when_no_credit_available(client):
    customer, _ = find_or_create_customer("4185551000")

    response = client.post(
        reverse("loyalty:record_purchase", kwargs={"customer_id": customer.pk}),
        {"action": "credit"},
    )

    assert response.status_code == 302
    assert Purchase.objects.filter(customer=customer).count() == 0
    assert CreditEntry.objects.filter(customer=customer).count() == 0


def test_issue_card_action_creates_eleven_credits(client):
    customer, _ = find_or_create_customer("4185551000")
    client.post(
        reverse("loyalty:record_purchase", kwargs={"customer_id": customer.pk}),
        {"action": "issue_card"},
    )
    assert (
        CreditEntry.objects.filter(
            customer=customer, origin=CreditEntry.Origin.CARD
        ).count()
        == 11
    )
