from apps.users.api.v1.admin.views.province_viewset import ProvinceViewSet
from django.urls import include, path
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("provinces", ProvinceViewSet, basename="admin-province")


urlpatterns = [
    path("", include(router.urls)),
]
