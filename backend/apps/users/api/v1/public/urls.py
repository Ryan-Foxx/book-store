from apps.users.api.v1.public.views.address_viewset import AddressViewSet
from apps.users.api.v1.public.views.province_viewset import ProvinceViewSet
from django.urls import include, path
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("addresses", AddressViewSet, basename="public-user-address")
router.register("provinces", ProvinceViewSet, basename="public-province")

djoser_router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
]
