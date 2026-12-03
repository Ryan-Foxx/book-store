from apps.users.models import City
from rest_framework import serializers


class ProvinceSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "name")


class CityListSerializer(serializers.ModelSerializer):
    province = ProvinceSerializer()

    class Meta:
        model = City
        fields = ("id", "province", "name", "created_at", "modified_at")


class CityDetailSerializer(serializers.ModelSerializer):
    province = ProvinceSerializer()

    class Meta:
        model = City
        fields = ("id", "province", "name", "created_at", "modified_at")


class CityBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "province", "name", "created_at", "modified_at")
        read_only_fields = ("id", "created_at", "modified_at")
