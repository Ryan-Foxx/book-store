from apps.users.models import Address, City, Province
from apps.users.services.address_services import create_address, update_address
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers


class ProvinceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Province
        fields = ("id", "name")


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "name")


class AddressListSerializer(serializers.ModelSerializer):
    city = serializers.StringRelatedField()

    class Meta:
        model = Address
        fields = (
            "id",
            "title",
            "city",
            "address_line",
        )


class AddressDetialSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    province = ProvinceSerializer(source="city.province", read_only=True)

    class Meta:
        model = Address
        fields = (
            "id",
            "title",
            "province",
            "city",
            "postal_code",
            "address_line",
            "recipient_name",
            "recipient_phone",
        )


class AddressBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = (
            "id",
            "city",
            "postal_code",
            "address_line",
            "title",
            "recipient_name",
            "recipient_phone",
        )
        read_only_fields = (
            "id",
            "user",
            "created_at",
            "modified_at",
        )

    def create(self, validated_data):
        request = self.context["request"]

        try:
            return create_address(user=request.user, **validated_data)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(getattr(exc, "message_dict", None) or exc.messages) from exc

    def update(self, instance, validated_data):
        try:
            return update_address(address=instance, **validated_data)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(getattr(exc, "message_dict", None) or exc.messages) from exc
