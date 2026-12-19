import uuid

from apps.carts.models import CartItem
from django.db.models import QuerySet


def get_public_cart_items_list_queryset(cart_id: uuid.UUID) -> QuerySet[CartItem]:
    """
    Returns ordered CartItems belonging to a specific cart with optimized book lookup.
    """
    return (
        CartItem.objects.select_related("book")
        .only(
            "id",
            "book__name",
            "book__avatar",
            "book__price",
            "quantity",
        )
        .filter(cart_id=cart_id)
        .order_by("-created_at")
    )
