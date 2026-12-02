from apps.users.models import Address
from apps.users.services.address_services import create_address, update_address
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers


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
    city = serializers.StringRelatedField()

    class Meta:
        model = Address
        fields = (
            "id",
            "title",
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
