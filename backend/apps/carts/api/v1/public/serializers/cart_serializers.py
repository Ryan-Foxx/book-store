from apps.books.models import Author, Book, Translator
from apps.carts.models import Cart, CartItem
from rest_framework import serializers


# ---------------------------------------------------------------------------
# Nested Serializers for Cart Detail View
# ---------------------------------------------------------------------------
class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ("id", "name")
        read_only_fields = ("id", "name")


class TranslatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Translator
        fields = ("id", "name")
        read_only_fields = ("id", "name")


class BookDetailSerializer(serializers.ModelSerializer):
    authors = AuthorSerializer(many=True, read_only=True)
    translators = TranslatorSerializer(many=True, read_only=True)
    publisher = serializers.CharField(source="publisher.name", default=None, read_only=True)
    language = serializers.CharField(source="language.name", read_only=True)
    price = serializers.IntegerField(read_only=True)

    class Meta:
        model = Book
        fields = (
            "id",
            "name",
            "avatar",
            "price",
            "authors",
            "translators",
            "publisher",
            "language",
        )
        read_only_fields = fields


class CartItemDetailSerializer(serializers.ModelSerializer):
    book = BookDetailSerializer(read_only=True)
    line_total = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ("id", "book", "quantity", "line_total")
        read_only_fields = fields

    def get_line_total(self, obj: CartItem) -> int:
        # Cast to integer for standard Toman currency representation
        return int(obj.book.price * obj.quantity)


class CartDetailSerializer(serializers.ModelSerializer):
    items = CartItemDetailSerializer(many=True, read_only=True)
    items_count = serializers.SerializerMethodField()
    total_items = serializers.SerializerMethodField()
    grand_total = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ("id", "items", "items_count", "total_items", "grand_total")
        read_only_fields = fields

    def get_items_count(self, obj: Cart) -> int:
        return len(obj.items.all())

    def get_total_items(self, obj: Cart) -> int:
        return sum(item.quantity for item in obj.items.all())

    def get_grand_total(self, obj: Cart) -> int:
        # Cast to integer for standard Toman currency representation
        return int(sum(item.book.price * item.quantity for item in obj.items.all()))


class CartBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ("id",)
        read_only_fields = fields
