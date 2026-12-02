from apps.users.models import Address


def get_public_address_list_queryset(user=None):
    return (
        Address.objects.filter(user=user)
        .select_related("city", "city__province")
        .only(
            "id",
            "title",
            "city__name",
            "city__province__name",
            "address_line",
        ).order_by("-id")
    )


def get_public_address_detial_queryset(user=None):
    return (
        Address.objects.filter(user=user)
        .select_related("city", "city__province")
        .only(
            "id",
            "city__name",
            "city__province__name",
            "postal_code",
            "address_line",
            "title",
            "recipient_name",
            "recipient_phone",
        )
    )


def get_public_address_base_queryset(user=None):
    queryset = Address.objects.all()
    if user is not None:
        queryset = queryset.filter(user=user)
    return queryset
