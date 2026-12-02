from apps.users.api.v1.public.serializers.address_serializers import (
    AddressBaseSerializer,
    AddressDetialSerializer,
    AddressListSerializer,
)
from apps.users.selectors.address_selectors import (
    get_public_address_base_queryset,
    get_public_address_detial_queryset,
    get_public_address_list_queryset,
)
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet


# Create your views here.
@extend_schema_view(
    list=extend_schema(summary="List all addresses", tags=["Public - Addresses"]),
    create=extend_schema(summary="Create a new address", tags=["Public - Addresses"]),
    retrieve=extend_schema(summary="Retrieve address details", tags=["Public - Addresses"]),
    update=extend_schema(summary="Update an address", tags=["Public - Addresses"]),
    partial_update=extend_schema(summary="Partially update an address", tags=["Public - Addresses"]),
    destroy=extend_schema(summary="Delete an address", tags=["Public - Addresses"]),
)
class AddressViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == "list":
            return AddressListSerializer
        if self.action == "retrieve":
            return AddressDetialSerializer
        return AddressBaseSerializer

    def get_queryset(self):
        user = self.request.user
        if self.action == "list":
            return get_public_address_list_queryset(user)
        if self.action == "retrieve":
            return get_public_address_detial_queryset(user)
        return get_public_address_base_queryset(user)
