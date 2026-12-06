from apps.users.api.v1.admin.filters.province_filters import ProvinceFilter
from apps.users.api.v1.admin.pagination.province_pagination import ProvincePagination
from apps.users.api.v1.admin.permissions.province_permissions import IsAdmin
from apps.users.api.v1.admin.serializers.province_serializers import ProvinceSerializer
from apps.users.selectors.province_selectors import get_admin_province_queryset
from core.permissions import IsOwner
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.viewsets import ModelViewSet


# Create your views here.
@extend_schema_view(
    list=extend_schema(summary="List all provinces", tags=["Admin - Provinces"]),
    create=extend_schema(summary="Create a new province", tags=["Admin - Provinces"]),
    retrieve=extend_schema(summary="Retrieve province details", tags=["Admin - Provinces"]),
    update=extend_schema(summary="Update a province", tags=["Admin - Provinces"]),
    partial_update=extend_schema(summary="Partially update a province", tags=["Admin - Provinces"]),
    destroy=extend_schema(summary="Delete a province", tags=["Admin - Provinces"]),
)
class ProvinceViewSet(ModelViewSet):
    permission_classes = [IsOwner | IsAdmin]
    pagination_class = ProvincePagination
    filterset_class = ProvinceFilter

    serializer_class = ProvinceSerializer
    queryset = get_admin_province_queryset()
