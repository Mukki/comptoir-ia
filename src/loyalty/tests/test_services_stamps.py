import pytest

from loyalty.models import CreditEntry
from loyalty.services import find_or_create_customer, register_stamp_purchase

pytestmark = pytest.mark.django_db


def _buy_coffees(customer, count):
    results = [register_stamp_purchase(customer) for _ in range(count)]
    return results


def test_ninth_stamp_purchase_grants_no_reward():
    customer, _ = find_or_create_customer("4185551000")
    results = _buy_coffees(customer, 9)
    assert all(result.reward_granted is None for result in results)
    assert CreditEntry.objects.filter(customer=customer).count() == 0


def test_tenth_stamp_purchase_grants_exactly_one_available_reward_credit():
    customer, _ = find_or_create_customer("4185551000")
    results = _buy_coffees(customer, 10)
    assert results[-1].reward_granted is not None
    assert all(result.reward_granted is None for result in results[:-1])
    rewards = CreditEntry.objects.filter(
        customer=customer, origin=CreditEntry.Origin.REWARD
    )
    assert rewards.count() == 1
    assert rewards.first().pk == results[-1].reward_granted.pk


def test_eleventh_stamp_purchase_grants_no_additional_reward():
    customer, _ = find_or_create_customer("4185551000")
    results = _buy_coffees(customer, 11)
    assert results[-1].reward_granted is None
    assert CreditEntry.objects.filter(customer=customer).count() == 1


def test_twentieth_stamp_purchase_grants_a_second_reward_while_first_is_unused():
    customer, _ = find_or_create_customer("4185551000")
    results = _buy_coffees(customer, 20)
    assert results[9].reward_granted is not None
    assert results[19].reward_granted is not None
    assert (
        CreditEntry.objects.filter(
            customer=customer, origin=CreditEntry.Origin.REWARD
        ).count()
        == 2
    )
