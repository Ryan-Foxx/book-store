from apps.users.api.v1.public.views.address_viewset import AddressViewSet
from apps.users.api.v1.public.views.province_viewset import ProvinceViewSet
from apps.users.api.v1.public.views.user_profile_views import UserProfileView
from django.urls import include, path
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("addresses", AddressViewSet, basename="public-user-address")
router.register("provinces", ProvinceViewSet, basename="public-province")


urlpatterns = [
    path("", include(router.urls)),

    # User Profile
    path("profile/me/", UserProfileView.as_view(), name="public-user-profile"),
]
