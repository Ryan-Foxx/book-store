from apps.users.models import MAX_ADDRESSES_PER_USER, Address
from apps.users.validators import normalize_ir_mobile
from django.core.exceptions import ValidationError
from django.db import transaction


@transaction.atomic
def create_address(*, user, **data) -> Address:
    user_model = type(user)
    user_model.objects.select_for_update().get(pk=user.pk)

    if Address.objects.filter(user_id=user.pk).count() >= MAX_ADDRESSES_PER_USER:
        raise ValidationError(f"A user can have at most {MAX_ADDRESSES_PER_USER} addresses.")

    phone = data.get("recipient_phone")
    if phone:
        data["recipient_phone"] = normalize_ir_mobile(phone)

    address = Address(user=user, **data)
    address.full_clean()
    address.save()
    return address
