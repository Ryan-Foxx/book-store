from apps.books.models import Book
from django.db.models import Q
from django_filters.rest_framework import (
    BaseInFilter,
    BooleanFilter,
    CharFilter,
    FilterSet,
    NumberFilter,
    OrderingFilter,
)


class NumberInFilter(BaseInFilter, NumberFilter):
    """
    Accepts comma-separated integers or multiple query params without hitting the DB:
    e.g. ?category=1,2,3 or ?category=1&category=2
    """
    pass


class BookFilter(FilterSet):
    # ------------------- Search -------------------
    search = CharFilter(method="filter_search", label="Search in name, authors, translators, category, publisher")

    # ------------------- Price -------------------
    min_price = NumberFilter(field_name="price", lookup_expr="gte", label="Minimum price")
    max_price = NumberFilter(field_name="price", lookup_expr="lte", label="Maximum price")

    # ------------------- Date Filters -------------------
    publication_year = NumberFilter(field_name="publication_date__year", label="Publication year")

    # ------------------- Availability & Stock -------------------
    in_stock = BooleanFilter(method="filter_in_stock", label="Only items currently in stock")

    # ------------------- Relational Filters (NO DB QUERIES FOR CHOICES) -------------------
    category = NumberInFilter(
        field_name="category",
        lookup_expr="in",
        label="Category IDs (comma-separated or multiple)",
    )
    authors = NumberInFilter(
        field_name="authors",
        lookup_expr="in",
        label="Author IDs (comma-separated or multiple)",
    )
    translators = NumberInFilter(
        field_name="translators",
        lookup_expr="in",
        label="Translator IDs (comma-separated or multiple)",
    )
    publisher = NumberInFilter(
        field_name="publisher",
        lookup_expr="in",
        label="Publisher IDs (comma-separated or multiple)",
    )
    language = NumberInFilter(
        field_name="language",
        lookup_expr="in",
        label="Language IDs (comma-separated or multiple)",
    )

    # ------------------- Ordering -------------------
    ordering = OrderingFilter(
        fields=(
            ("price", "price"),
            ("publication_date", "publication_date"),
            ("number_of_pages", "number_of_pages"),
            ("created_at", "created_at"),
            ("name", "name"),
        ),
        field_labels={
            "price": "Price",
            "publication_date": "Publication date",
            "number_of_pages": "Number of pages",
            "created_at": "Creation date",
            "name": "Book name",
        },
    )

    class Meta:
        model = Book
        fields = [
            "search",
            "min_price",
            "max_price",
            "publication_year",
            "in_stock",
            "category",
            "authors",
            "translators",
            "publisher",
            "language",
        ]

    def filter_search(self, queryset, name, value):
        if not value:
            return queryset
        return queryset.filter(
            Q(name__icontains=value)
            | Q(authors__name__icontains=value)
            | Q(translators__name__icontains=value)
            | Q(category__title__icontains=value)
            | Q(publisher__name__icontains=value)
        )

    def filter_in_stock(self, queryset, name, value):
        if value is True:
            return queryset.filter(inventory__gt=0)
        elif value is False:
            return queryset.filter(inventory=0)
        return queryset

    def filter_queryset(self, queryset):
        """
        Ensures distinct results only when joins on M2M relations or search occur,
        preventing duplicate items and wrong pagination count without performance overhead.
        """
        qs = super().filter_queryset(queryset)
        
        m2m_params = {"search", "category", "authors", "translators"}
        if any(param in self.data for param in m2m_params):
            return qs.distinct()
            
        return qs
