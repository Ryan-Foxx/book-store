from apps.users.models import City
from django.db.models import Q
from django_filters.rest_framework import CharFilter, FilterSet, OrderingFilter


class CityFilter(FilterSet):

    # Search
    search = CharFilter(method="filter_search")

    # Ordering
    ordering = OrderingFilter(
        fields=(
            ("id", "id"),
            ("created_at", "created_at"),
            ("modified_at", "modified_at"),
        ),
        field_labels={
            "id": "id",
            "created_at": "created_at",
            "modified_at": "modified_at",
        },
    )

    class Meta:
        model = City
        fields = ()

    def filter_search(self, queryset, name, value):
        return queryset.filter(Q(name__icontains=value) | Q(province__name__icontains=value)).distinct()
