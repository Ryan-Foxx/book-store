from apps.users.models import Address
from django.db.models import Q
from django_filters.rest_framework import CharFilter, FilterSet, OrderingFilter


class AddressFilter(FilterSet):

    # Search
    search = CharFilter(method="filter_search")

    # Ordering
    ordering = OrderingFilter(
        fields=(
            ("id", "id"),
            ("user__username", "username"),
            ("city__province__name", "province"),
            ("city__name", "city"),
            ("recipient_name", "recipient_name"),
            ("created_at", "created_at"),
            ("modified_at", "modified_at"),
        ),
        field_labels={
            "id": "id",
            "user__username": "username",
            "city__province__name": "province",
            "city__name": "city",
            "recipient_name": "recipient_name",
            "created_at": "created_at",
            "modified_at": "modified_at",
        },
    )

    class Meta:
        model = Address
        fields = ()

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(user__username__icontains=value)
            | Q(city__province__name__icontains=value)
            | Q(city__name__icontains=value)
            | Q(title__icontains=value)
            | Q(recipient_name__icontains=value)
        ).distinct()
