from apps.users.models import MAX_ADDRESSES_PER_USER, Address
from django import forms


class AddressAdminForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()

        # Existing addresses do not increase the user's address count.
        if self.instance.pk:
            return cleaned_data

        user = cleaned_data.get("user")
        if user is None:
            return cleaned_data

        address_count = Address.objects.filter(user=user).count()

        if address_count >= MAX_ADDRESSES_PER_USER:
            self.add_error(
                "user",
                f"A user can have at most {MAX_ADDRESSES_PER_USER} addresses.",
            )

        return cleaned_data
