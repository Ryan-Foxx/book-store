from apps.users.api.v1.views.address_viewset import AddressViewSet
from apps.users.api.v1.views.custom_djoser_viewsets import CustomUserViewSet
from apps.users.api.v1.views.logout_views import LogoutView
from apps.users.api.v1.views.province_viewset import ProvinceViewSet
from apps.users.api.v1.views.user_profile_views import UserProfileView
from django.urls import include, path
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("addresses", AddressViewSet, basename="public-user-address")
router.register("provinces", ProvinceViewSet, basename="public-province")

djoser_router = DefaultRouter()
djoser_router.register("users", CustomUserViewSet, basename="custom-user")

urlpatterns = [
    path("public/", include(router.urls)),
    
    # Users (Djoser endpoints powered by CustomUserViewSet)
    path("auth/", include(djoser_router.urls)),

    # User Profile
    path("auth/profile/me/", UserProfileView.as_view(), name="user-profile"),

    # JWT Authentication Endpoints from Djoser
    path("auth/", include("djoser.urls.jwt")),

    # Logout
    path("auth/logout/", LogoutView.as_view(), name="logout"),
]
