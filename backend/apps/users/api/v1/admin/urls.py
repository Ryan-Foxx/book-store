from apps.users.api.v1.admin.views.address_viewset import AddressViewSet
from apps.users.api.v1.admin.views.city_viewset import CityViewSet
from apps.users.api.v1.admin.views.province_viewset import ProvinceViewSet
from django.urls import include, path
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("provinces", ProvinceViewSet, basename="admin-province")
router.register("cities", CityViewSet, basename="admin-city")
router.register("addresses", AddressViewSet, basename="admin-address")


urlpatterns = [
    path("", include(router.urls)),
]
