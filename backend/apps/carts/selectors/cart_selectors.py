import uuid

from apps.books.models import Author, Translator
from apps.carts.models import Cart, CartItem
from django.db.models import Prefetch, QuerySet
from rest_framework.exceptions import NotFound


def get_public_cart_base_queryset() -> QuerySet[Cart]:
    """
    Return basic queryset for cart operations that do not require item details.
    """
    return Cart.objects.all()


def get_public_cart_detail_queryset() -> QuerySet[Cart]:
    """
    Returns a detailed queryset for Cart retrieval with all nested
    relations optimized using select_related, prefetch_related, and only().
    """
    # 1. Optimize Book relations (Authors, Translators, Publisher, Language)
    # We only fetch fields used in BookDetailSerializer and CartItemBookSerializer.
    cart_items_prefetch = Prefetch(
        "items",
        queryset=CartItem.objects.select_related(
            "book",
            "book__publisher",
            "book__language",
        )
        .prefetch_related(
            Prefetch("book__authors", queryset=Author.objects.only("name")),
            Prefetch("book__translators", queryset=Translator.objects.only("name")),
        )
        .only(
            "id",
            "cart",
            "quantity",
            "book__name",
            "book__avatar",
            "book__price",
            "book__publisher__name",
            "book__language__name",
        )
        .order_by("-created_at"),
    )

    return Cart.objects.prefetch_related(cart_items_prefetch).only("id")


def get_cart_by_lookup(cart_lookup: str) -> Cart:
    """
    Validate string representation of cart UUID and return the Cart instance.
    Raises 404 NotFound if the format is invalid or the record does not exist.
    """
    try:
        cart_id = uuid.UUID(str(cart_lookup))
    except (ValueError, TypeError, AttributeError):
        raise NotFound(detail="Cart not found.")

    cart = Cart.objects.filter(id=cart_id).only("id").first()

    if not cart:
        raise NotFound(detail="Cart not found.")

    return cart


