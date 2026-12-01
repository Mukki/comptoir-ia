from django import forms


class CustomerLookupForm(forms.Form):
    phone_number = forms.CharField(label="Numéro de téléphone", max_length=20)
    display_name = forms.CharField(label="Nom", max_length=100, required=False)
