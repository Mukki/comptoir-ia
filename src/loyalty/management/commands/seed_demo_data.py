from django.core.management.base import BaseCommand

from loyalty.services import (
    find_or_create_customer,
    issue_prepaid_card,
    record_purchase,
    register_stamp_purchase,
)


class Command(BaseCommand):
    help = (
        "Create a few demo customers with realistic loyalty state, for manual testing."
    )

    def handle(self, *args, **options):
        # Goes through services.py, not loaddata: a fixture would create
        # Purchase/CreditEntry rows directly and bypass the business rules
        # (e.g. the reward-granting logic) those services enforce.
        alex, _ = find_or_create_customer("4185551000", display_name="Alex Tremblay")
        for _ in range(12):
            register_stamp_purchase(alex)
        self.stdout.write(
            self.style.SUCCESS(
                f"Alex Tremblay ({alex.phone_number}): 12 stamp purchases, 1 banked reward"
            )
        )

        sam, _ = find_or_create_customer("4185552000", display_name="Sam Tremblay")
        issue_prepaid_card(sam)
        record_purchase(sam, use_credit=True)
        self.stdout.write(
            self.style.SUCCESS(
                f"Sam Tremblay ({sam.phone_number}): prepaid card, 1 of 11 credits used"
            )
        )

        jo, _ = find_or_create_customer("4185553000", display_name="Jo Bouchard")
        for _ in range(3):
            register_stamp_purchase(jo)
        self.stdout.write(
            self.style.SUCCESS(f"Jo Bouchard ({jo.phone_number}): 3 of 10 stamps")
        )
