from apps.users.api.v1.admin.filters.city_filters import CityFilter
from apps.users.api.v1.admin.pagination.city_pagination import CityPagination
from apps.users.api.v1.admin.permissions.city_permissions import IsAdmin
from apps.users.api.v1.admin.serializers.city_serializers import (
    CityBaseSerializer,
    CityDetailSerializer,
    CityListSerializer,
)
from apps.users.selectors.city_selectors import (
    get_admin_city_base_queryset,
    get_admin_city_detail_queryset,
    get_admin_city_list_queryset,
)
from core.permissions import IsOwner
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.viewsets import ModelViewSet


# Create your views here.
@extend_schema_view(
    list=extend_schema(summary="List all cities", tags=["Admin - Cities"]),
    create=extend_schema(summary="Create a new city", tags=["Admin - Cities"]),
    retrieve=extend_schema(summary="Retrieve city details", tags=["Admin - Cities"]),
    update=extend_schema(summary="Update a city", tags=["Admin - Cities"]),
    partial_update=extend_schema(summary="Partially update a city", tags=["Admin - Cities"]),
    destroy=extend_schema(summary="Delete a city", tags=["Admin - Cities"]),
)
class CityViewSet(ModelViewSet):
    permission_classes = [IsOwner | IsAdmin]
    pagination_class = CityPagination
    filterset_class = CityFilter

    def get_serializer_class(self):
        if self.action == "list":
            return CityListSerializer
        elif self.action == "retrieve":
            return CityDetailSerializer
        return CityBaseSerializer

    def get_queryset(self):
        if self.action == "list":
            return get_admin_city_list_queryset()
        elif self.action == "retrieve":
            return get_admin_city_detail_queryset()
        return get_admin_city_base_queryset()
