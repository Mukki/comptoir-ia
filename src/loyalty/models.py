from django.core.validators import RegexValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone

digits_only = RegexValidator(r"^\d+$", "Phone number must contain digits only.")


class Customer(models.Model):
    phone_number = models.CharField(
        max_length=20, unique=True, validators=[digits_only]
    )
    display_name = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.display_name or self.phone_number


class PrepaidCardIssuance(models.Model):
    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT, related_name="card_issuances"
    )
    issued_at = models.DateTimeField(default=timezone.now)
    credits_included = models.PositiveSmallIntegerField(default=11)

    def __str__(self):
        return f"{self.customer} - {self.credits_included} credits ({self.issued_at:%Y-%m-%d})"


class CreditEntry(models.Model):
    class Origin(models.TextChoices):
        REWARD = "reward", "Reward"
        CARD = "card", "Prepaid card"

    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT, related_name="credits"
    )
    origin = models.CharField(max_length=10, choices=Origin.choices)
    issuance = models.ForeignKey(
        PrepaidCardIssuance,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="credits",
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        # Literal strings, not Origin.CARD/Origin.REWARD: a nested Meta class
        # has no access to CreditEntry's own still-being-built namespace.
        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(origin="card", issuance__isnull=False)
                    | Q(origin="reward", issuance__isnull=True)
                ),
                name="issuance_set_iff_card_origin",
            )
        ]

    def __str__(self):
        return f"{self.get_origin_display()} credit for {self.customer}"


class Purchase(models.Model):
    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT, related_name="purchases"
    )
    served_at = models.DateTimeField(default=timezone.now)
    consumed_credit = models.OneToOneField(
        CreditEntry,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="redeemed_in",
    )

    def __str__(self):
        kind = "credit" if self.consumed_credit_id else "stamp"
        return (
            f"Purchase ({kind}) for {self.customer} at {self.served_at:%Y-%m-%d %H:%M}"
        )
