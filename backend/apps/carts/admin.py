from django.contrib import admin

from .models import Cart, CartItem


class CartItemInline(admin.TabularInline):
    """
    Inline admin descriptor for CartItem to display
    items directly within the Cart change view.
    """

    model = CartItem
    extra = 0
    min_num = 0
    autocomplete_fields = ["book"]
    readonly_fields = ["line_total", "created_at", "updated_at"]
    fields = ["book", "quantity", "line_total", "created_at", "updated_at"]

    @admin.display(description="Line Total")
    def line_total(self, obj):
        """
        Calculate total price for this row (unit price * quantity).
        Formats with thousand separators.
        """
        if obj.id and obj.book:
            total = obj.book.price * obj.quantity
            return f"{total:,}"
        return "-"


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Cart model.
    Optimized for UUID-based guest/session carts.
    """

    list_display = [
        "id",
        "total_items_count",
        "cart_total_price",
        "created_at",
        "updated_at",
    ]
    list_filter = ["created_at", "updated_at"]
    search_fields = ["id"]
    readonly_fields = ["id", "cart_total_price", "created_at", "updated_at"]
    inlines = [CartItemInline]
    ordering = ["-updated_at"]

    def get_queryset(self, request):
        """
        Optimize database roundtrips by prefetching
        items along with their associated books.
        """
        queryset = super().get_queryset(request)
        return queryset.prefetch_related("items__book")

    @admin.display(description="Total Quantity")
    def total_items_count(self, obj):
        """
        Calculate the aggregate sum of book quantities in this cart.
        Uses in-memory items fetched via prefetch_related.
        """
        return sum(item.quantity for item in obj.items.all())

    @admin.display(description="Cart Total")
    def cart_total_price(self, obj):
        """
        Calculate the grand total price for all items in the cart.
        """
        total = sum(item.book.price * item.quantity for item in obj.items.all())
        return f"{total:,}"


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    """
    Standalone admin for CartItem to allow direct search and inspection.
    """

    list_display = [
        "id",
        "cart_id",
        "book",
        "quantity",
        "unit_price",
        "line_total",
        "created_at",
        "updated_at",
    ]
    list_filter = ["created_at", "updated_at"]
    search_fields = ["cart__id", "book__name"]
    autocomplete_fields = ["cart", "book"]
    readonly_fields = ["created_at", "updated_at", "unit_price", "line_total"]
    ordering = ["-updated_at"]

    def get_queryset(self, request):
        """
        Optimize queries using select_related for foreign keys
        to avoid N+1 query overhead.
        """
        queryset = super().get_queryset(request)
        return queryset.select_related("cart", "book")

    @admin.display(description="Unit Price")
    def unit_price(self, obj):
        """Display the book's individual unit price."""
        if obj.book:
            return f"{obj.book.price:,}"
        return "-"

    @admin.display(description="Line Total")
    def line_total(self, obj):
        """Display line total (quantity * unit price)."""
        if obj.book:
            total = obj.book.price * obj.quantity
            return f"{total:,}"
        return "-"
