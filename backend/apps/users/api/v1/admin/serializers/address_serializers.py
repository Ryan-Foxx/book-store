from apps.users.models import Address, City, Province
from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username")


class ProvinceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Province
        fields = ("id", "name")


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "name")


class AddressListSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    province = ProvinceSerializer(source="city.province", read_only=True)

    class Meta:
        model = Address
        fields = (
            "id",
            "user",
            "province",
            "city",
            "postal_code",
            "address_line",
            "title",
            "recipient_name",
            "recipient_phone",
            "created_at",
            "modified_at",
        )


class AddressDetailSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    province = ProvinceSerializer(source="city.province", read_only=True)

    class Meta:
        model = Address
        fields = (
            "id",
            "user",
            "province",
            "city",
            "postal_code",
            "address_line",
            "title",
            "recipient_name",
            "recipient_phone",
            "created_at",
            "modified_at",
        )


class AddressBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = (
            "id",
            "user",
            "city",
            "postal_code",
            "address_line",
            "title",
            "recipient_name",
            "recipient_phone",
            "created_at",
            "modified_at",
        )
        read_only_fields = ("id", "created_at", "modified_at")
