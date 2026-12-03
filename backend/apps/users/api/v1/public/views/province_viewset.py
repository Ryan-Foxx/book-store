from apps.users.api.v1.public.serializers.province_serializers import (
    CityListSerializer,
    ProvinceListSerializer,
)
from apps.users.selectors.province_selectors import (
    get_cities_by_province_queryset,
    get_public_province_queryset,
)
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import mixins, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


# Create your views here.
@extend_schema_view(
    list=extend_schema(summary="List all provinces", tags=["Public - Provinces"]),
    cities=extend_schema(
        summary="List all cities for a specific province",
        responses={200: CityListSerializer(many=True)},
        tags=["Public - Provinces"],
    ),
)
class ProvinceViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    """
    Exposes only:
    - GET /api/v1/public/provinces/
    - GET /api/v1/public/provinces/{id}/cities/
    """

    permission_classes = [IsAuthenticated]

    serializer_class = ProvinceListSerializer
    queryset = get_public_province_queryset()

    @action(detail=True, methods=["get"], url_path="cities")
    def cities(self, request, pk=None):
        # Checking whether the province itself exists using: `self.get_object()`
        # (to prevent a 200 response with an empty list in the case of an incorrect ID) and returning a 404 response.
        self.get_object()

        cities_queryset = get_cities_by_province_queryset(province_id=pk)
        serializer = CityListSerializer(cities_queryset, many=True)
        return Response(serializer.data)
