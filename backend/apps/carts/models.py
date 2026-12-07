import uuid

from django.core.validators import MinValueValidator
from django.db import models


class Cart(models.Model):
    """
    Represents a shopping cart session in the bookstore.

    Design rationale & Key Decisions:
    - Primary Key (`id`): Uses UUIDv4 instead of an auto-incrementing integer
      to prevent ID enumeration attacks (Insecure Direct Object References).
      This allows guest/unauthenticated users to interact with their cart safely
      via public endpoints without exposing sequence counts or predictable IDs.
      Marked with `editable=False` to prevent form/admin-level manipulation.
    - Cascading Deletion (`on_delete=models.CASCADE`): A cart is an ephemeral entity
      associated with an active shopping session. If a user account is deleted,
      incomplete shopping carts are dropped automatically.
    - Timestamps (`created_at`, `updated_at`): `updated_at` allows tracking cart
      freshness, making it straightforward to identify and purge abandoned carts
      via background worker tasks.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "cart"
        verbose_name_plural = "carts"

    def __str__(self):
        return f"Cart {self.id}"


class CartItem(models.Model):
    """
    Represents a specific book entry and its associated quantity in a shopping cart.

    Design rationale & Key Decisions:
    - Relationship to Book (`book`): Defined using the lazy string reference
      'books.Book' to avoid circular imports. Cascades on delete (`on_delete=models.CASCADE`)
      so that if a book is removed from the catalog, unfinalized cart entries are cleaned up
      automatically rather than blocking the deletion via `PROTECT`.
    - Quantity Validation (`MinValueValidator(1)`): Validates on the application/form/serializer
      layer to guarantee that an item count cannot be set below 1. Zero or negative quantities
      are invalid shopping states and must be handled as item removals.
    - Idempotency & Uniqueness (`UniqueConstraint`): Constrains `['cart', 'book']` to enforce
      that each unique book occurs at most once per cart. Any quantity increment or decrement
      must modify the existing record rather than instantiating a duplicate row.
    - Database Integrity (`CheckConstraint`): Enforces `quantity >= 1` directly at the RDBMS
      engine level (`Q(quantity__gte=1)`). This guarantees data integrity even when operations
      bypass standard model validation (e.g., bulk updates, raw queries, or direct DB mutations).
    """

    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    book = models.ForeignKey("books.Book", on_delete=models.CASCADE, related_name="cart_items")
    quantity = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)], default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "cart item"
        verbose_name_plural = "cart items"
        constraints = [
            models.UniqueConstraint(fields=["cart", "book"], name="unique_book_per_cart"),
            models.CheckConstraint(condition=models.Q(quantity__gte=1), name="cart_item_quantity_gte_one"),
        ]

    def __str__(self):
        return f"{self.quantity} x {self.book.name} in Cart {self.cart.id}"
