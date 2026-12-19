import uuid

from apps.carts.api.v1.public.serializers.cart_serializers import (
    CartBaseSerializer,
    CartDetailSerializer,
)
from apps.carts.selectors.cart_selectors import (
    get_public_cart_base_queryset,
    get_public_cart_detail_queryset,
)
from django.core.exceptions import ValidationError as DjangoValidationError
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import mixins
from rest_framework.exceptions import NotFound
from rest_framework.viewsets import GenericViewSet


@extend_schema_view(
    create=extend_schema(summary="Create a new cart", tags=["Public - Carts"]),
    retrieve=extend_schema(summary="Retrieve cart details", tags=["Public - Carts"]),
    destroy=extend_schema(summary="Delete a cart", tags=["Public - Carts"]),
)
class CartViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet,
):
    """
    Public Cart ViewSet.
    Access is controlled purely by possession of the secret Cart UUID.
    """

    def get_serializer_class(self):
        if self.action == "retrieve":
            return CartDetailSerializer
        return CartBaseSerializer

    def get_queryset(self):
        if self.action == "retrieve":
            return get_public_cart_detail_queryset()
        return get_public_cart_base_queryset()

    def get_object(self):
        """
        Safely fetch cart object. Converts malformed UUID errors
        from database driver into standard 404 NotFound.
        """
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        lookup_value = self.kwargs.get(lookup_url_kwarg)

        try:
            uuid.UUID(str(lookup_value))
        except (ValueError, TypeError, AttributeError):
            raise NotFound(detail="Cart not found.")

        try:
            return super().get_object()
        except DjangoValidationError:
            raise NotFound(detail="Cart not found.")
