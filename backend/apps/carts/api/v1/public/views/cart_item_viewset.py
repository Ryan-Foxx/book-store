from apps.carts.api.v1.public.serializers.cart_item_serializers import (
    CartItemCreateSerializer,
    CartItemListResponseSerializer,
    CartItemReadSerializer,
    CartItemUpdateSerializer,
)
from apps.carts.selectors.cart_item_selectors import get_public_cart_items_list_queryset
from apps.carts.selectors.cart_selectors import get_cart_by_lookup
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import status
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet


@extend_schema_view(
    list=extend_schema(
        summary="List all cart items",
        responses=CartItemListResponseSerializer,
        tags=["Public - Carts"],
    ),
    create=extend_schema(summary="Create a new cart item", tags=["Public - Carts"]),
    retrieve=extend_schema(summary="Retrieve cart item details", tags=["Public - Carts"]),
    partial_update=extend_schema(summary="Partially update a cart item", tags=["Public - Carts"]),
    destroy=extend_schema(summary="Delete a cart item", tags=["Public - Carts"]),
)
class CartItemViewSet(ModelViewSet):
    """
    Nested ViewSet for operations on items within a specific Cart.
    Ensures parent cart validity and isolates items by cart_id.
    """

    http_method_names = ["get", "post", "patch", "delete", "head", "options"]

    def initial(self, request, *args, **kwargs):
        """
        Validate that the parent cart exists and has a valid UUID format
        before executing any action.
        """
        super().initial(request, *args, **kwargs)
        cart_pk = self.kwargs.get("cart_pk")

        # Handles UUID format validation and 404 existence check
        self.cart = get_cart_by_lookup(cart_pk)

    def get_serializer_class(self):
        if self.action == "create":
            return CartItemCreateSerializer
        elif self.action == "partial_update":
            return CartItemUpdateSerializer
        return CartItemReadSerializer

    def get_queryset(self):
        return get_public_cart_items_list_queryset(cart_id=self.cart.id)

    def get_serializer_context(self):
        context = super().get_serializer_context()
        if hasattr(self, "cart"):
            context["cart"] = self.cart
        return context

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)

        return Response(
            {
                "items_count": len(serializer.data),
                "results": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()

        response_serializer = CartItemReadSerializer(instance, context=self.get_serializer_context())
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_instance = serializer.save()

        response_serializer = CartItemReadSerializer(updated_instance, context=self.get_serializer_context())
        return Response(response_serializer.data, status=status.HTTP_200_OK)

    def perform_destroy(self, instance):
        instance.delete()
        self.cart.save(update_fields=["updated_at"])
