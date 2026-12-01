from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from loyalty.forms import CustomerLookupForm
from loyalty.models import Customer
from loyalty.services import (
    NoAvailableCreditError,
    credit_summary,
    find_or_create_customer,
    issue_prepaid_card,
    record_purchase,
)


def find_or_create_customer_view(request):
    if request.method == "POST":
        form = CustomerLookupForm(request.POST)
        if form.is_valid():
            customer, _created = find_or_create_customer(
                form.cleaned_data["phone_number"], form.cleaned_data["display_name"]
            )
            return redirect("loyalty:record_purchase", customer_id=customer.pk)
    else:
        form = CustomerLookupForm()
    return render(request, "loyalty/find_or_create_customer.html", {"form": form})


def record_purchase_view(request, customer_id):
    customer = get_object_or_404(Customer, pk=customer_id)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "stamp":
            record_purchase(customer, use_credit=False)
            messages.success(request, "Achat enregistré.")
        elif action == "credit":
            # The redeem button is only shown when a credit is available,
            # but this is re-checked here regardless: permissions and
            # business rules are never enforced only in what is displayed.
            try:
                record_purchase(customer, use_credit=True)
            except NoAvailableCreditError:
                messages.error(request, "Aucun crédit disponible pour ce client.")
            else:
                messages.success(request, "Café offert ou carte utilisé.")
        elif action == "issue_card":
            issue_prepaid_card(customer)
            messages.success(request, "Carte prépayée émise (11 cafés).")
        return redirect("loyalty:record_purchase", customer_id=customer.pk)

    summary = credit_summary(customer)
    return render(
        request,
        "loyalty/record_purchase.html",
        {"customer": customer, "summary": summary},
    )
