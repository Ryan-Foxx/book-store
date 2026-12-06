from apps.users.models import Province
from rest_framework import serializers


class ProvinceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Province
        fields = ("id", "name", "created_at", "modified_at")
        read_only_fields = ("id", "created_at", "modified_at")
