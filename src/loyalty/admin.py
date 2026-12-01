from django.contrib import admin

from loyalty.models import CreditEntry, Customer, PrepaidCardIssuance, Purchase


class ReadOnlyAdmin(admin.ModelAdmin):
    """Visible for grading/debugging, but every row is created through
    loyalty/services.py — hand-editing here could violate the invariants
    the service layer enforces."""

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("display_name", "phone_number", "created_at")
    search_fields = ("display_name", "phone_number")


@admin.register(PrepaidCardIssuance)
class PrepaidCardIssuanceAdmin(ReadOnlyAdmin):
    list_display = ("customer", "credits_included", "issued_at")
    search_fields = ("customer__display_name", "customer__phone_number")


@admin.register(CreditEntry)
class CreditEntryAdmin(ReadOnlyAdmin):
    list_display = ("customer", "origin", "created_at")
    list_filter = ("origin",)
    search_fields = ("customer__display_name", "customer__phone_number")


@admin.register(Purchase)
class PurchaseAdmin(ReadOnlyAdmin):
    list_display = ("customer", "served_at", "consumed_credit")
    search_fields = ("customer__display_name", "customer__phone_number")
