from apps.books.models import Book
from apps.carts.models import CartItem
from django.db import IntegrityError, transaction
from rest_framework import serializers

# Define cart item capacity limit as a clear constant
MAX_CART_ITEMS_LIMIT = 20


# ---------------------------------------------------------------------------
# CartItem Specific Serializers (Create / Read / Update)
# ---------------------------------------------------------------------------
class BookDetailSerializer(serializers.ModelSerializer):
    """
    Compact book representation used in CartItem endpoint responses.
    """

    price = serializers.IntegerField(read_only=True)

    class Meta:
        model = Book
        fields = ("id", "name", "avatar", "price")
        read_only_fields = fields


class CartItemReadSerializer(serializers.ModelSerializer):
    """
    Standard unified response serializer for CartItem (Read / Created / Updated).
    """

    book = BookDetailSerializer(read_only=True)
    line_total = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ("id", "book", "quantity", "line_total")
        read_only_fields = fields

    def get_line_total(self, obj: CartItem) -> int:
        # Cast to integer for standard Toman currency representation
        return int(obj.book.price * obj.quantity)


class CartItemCreateSerializer(serializers.ModelSerializer):
    """
    Handles item creation in a cart with validation for book activity,
    inventory availability, quantity limits (1-6), duplicate item handling,
    and cart capacity constraints.
    """

    quantity = serializers.IntegerField(
        min_value=1,
        max_value=6,
        default=1,
        help_text="Quantity must be between 1 and 6.",
    )

    class Meta:
        model = CartItem
        fields = ("id", "book", "quantity")
        read_only_fields = ("id",)

    def validate(self, attrs):
        book = attrs.get("book")
        quantity = attrs.get("quantity", 1)
        cart = self.context["cart"]

        # 1. Check if the book is active in catalog
        if not book.is_active:
            raise serializers.ValidationError({"book": "This book is currently unavailable for purchase."})

        # 2. Check if inventory suffices for the requested quantity
        if book.inventory < quantity:
            raise serializers.ValidationError({"quantity": f"Insufficient stock. Available stock is {book.inventory}."})

        # 3. Check for duplicates in the current cart
        if CartItem.objects.filter(cart=cart, book=book).exists():
            raise serializers.ValidationError(
                {"book": "This book is already in your cart. Update its quantity instead."}
            )

        # 4. Enforce cart capacity limit (Maximum 20 distinct items)
        if CartItem.objects.filter(cart=cart).count() >= MAX_CART_ITEMS_LIMIT:
            raise serializers.ValidationError(
                {
                    "cart": (
                        f"Cart item limit reached. You cannot add more than "
                        f"{MAX_CART_ITEMS_LIMIT} distinct items to your cart."
                    )
                }
            )

        return attrs

    def create(self, validated_data):
        cart = self.context["cart"]

        try:
            # Handle potential concurrent identical requests hitting DB UniqueConstraint
            with transaction.atomic():
                cart_item = CartItem.objects.create(cart=cart, **validated_data)
                # Touch cart to update its updated_at timestamp
                cart.save(update_fields=["updated_at"])
                return cart_item
        except IntegrityError:
            raise serializers.ValidationError(
                {"book": "This book is already in your cart. Update its quantity instead."}
            )


class CartItemUpdateSerializer(serializers.ModelSerializer):
    """
    Handles partial update (PATCH) of CartItem quantity (range 1-6).
    Re-validates book availability and inventory against the new quantity.
    """

    quantity = serializers.IntegerField(
        min_value=1,
        max_value=6,
        help_text="Quantity must be between 1 and 6.",
    )

    class Meta:
        model = CartItem
        fields = ("quantity",)

    def validate_quantity(self, value: int) -> int:
        cart_item = self.instance
        book = cart_item.book

        # Re-check book status and inventory
        if not book.is_active:
            raise serializers.ValidationError("This book is currently unavailable for purchase.")

        if book.inventory < value:
            raise serializers.ValidationError(f"Insufficient stock. Available stock is {book.inventory}.")

        return value

    def update(self, instance, validated_data):
        instance = super().update(instance, validated_data)
        # Touch cart to update its updated_at timestamp
        instance.cart.save(update_fields=["updated_at"])
        return instance


# ---------------------------------------------------------------------------
# CartItem Specific Serializers For (Swagger Ui)
# ---------------------------------------------------------------------------
class CartItemListResponseSerializer(serializers.Serializer):
    items_count = serializers.IntegerField()
    results = CartItemReadSerializer(many=True)
