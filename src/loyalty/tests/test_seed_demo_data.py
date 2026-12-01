import pytest
from django.core.management import call_command

from loyalty.models import Customer

pytestmark = pytest.mark.django_db


def test_seed_demo_data_command_runs_without_error_and_creates_customers():
    call_command("seed_demo_data")
    assert Customer.objects.count() == 3
