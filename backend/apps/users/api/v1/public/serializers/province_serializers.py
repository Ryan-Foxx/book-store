from apps.users.models import City, Province
from rest_framework import serializers


class ProvinceListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Province
        fields = ("id", "name")


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "name")
