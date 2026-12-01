from django.urls import path

from loyalty import views

app_name = "loyalty"

urlpatterns = [
    path("", views.find_or_create_customer_view, name="find_or_create_customer"),
    path(
        "customers/<int:customer_id>/purchase/",
        views.record_purchase_view,
        name="record_purchase",
    ),
]
