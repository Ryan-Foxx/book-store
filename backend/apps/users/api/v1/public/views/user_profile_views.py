from apps.users.api.v1.public.serializers.user_profile_serializers import (
    UserProfileSerializer,
)
from apps.users.models import UserProfile
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.exceptions import NotFound
from rest_framework.generics import RetrieveUpdateAPIView
from rest_framework.permissions import IsAuthenticated


# Create your views here.
@extend_schema_view(
    get=extend_schema(summary="Retrieve profile details", tags=["Public - Profile"]),
    put=extend_schema(summary="Update a profile", tags=["Public - Profile"]),
    patch=extend_schema(summary="Partially update a profile", tags=["Public - Profile"]),
)
class UserProfileView(RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserProfileSerializer

    def get_object(self):
        try:
            return self.request.user.profile
        except UserProfile.DoesNotExist:
            raise NotFound("Profile not found for this user.")
