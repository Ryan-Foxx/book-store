from apps.users.api.v1.admin.filters.address_filters import AddressFilter
from apps.users.api.v1.admin.pagination.address_pagination import AddressPagination
from apps.users.api.v1.admin.permissions.address_permissions import IsAdmin
from apps.users.api.v1.admin.serializers.address_serializers import (
    AddressBaseSerializer,
    AddressDetailSerializer,
    AddressListSerializer,
)
from apps.users.selectors.address_selectors import (
    get_admin_address_base_queryset,
    get_admin_address_detial_queryset,
    get_admin_address_list_queryset,
)
from core.permissions import IsOwner
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.viewsets import ModelViewSet


# Create your views here.
@extend_schema_view(
    list=extend_schema(summary="List all addresses", tags=["Admin - addresses"]),
    create=extend_schema(summary="Create a new address", tags=["Admin - addresses"]),
    retrieve=extend_schema(summary="Retrieve address details", tags=["Admin - addresses"]),
    update=extend_schema(summary="Update an address", tags=["Admin - addresses"]),
    partial_update=extend_schema(summary="Partially update an address", tags=["Admin - addresses"]),
    destroy=extend_schema(summary="Delete an address", tags=["Admin - addresses"]),
)
class AddressViewSet(ModelViewSet):
    permission_classes = [IsOwner | IsAdmin]
    pagination_class = AddressPagination
    filterset_class = AddressFilter

    def get_serializer_class(self):
        if self.action == "list":
            return AddressListSerializer
        elif self.action == "retrieve":
            return AddressDetailSerializer
        return AddressBaseSerializer

    def get_queryset(self):
        if self.action == "list":
            return get_admin_address_list_queryset()
        elif self.action == "retrieve":
            return get_admin_address_detial_queryset()
        return get_admin_address_base_queryset()
