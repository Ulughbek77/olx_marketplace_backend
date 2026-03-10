from __future__ import annotations

from rest_framework import serializers

from apps.core.constants import UserRole
from apps.sellers.models import SellerProfile
from apps.users.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "first_name",
            "last_name",
            "phone_number",
            "role",
            "avatar",
            "is_active",
            "date_joined",
            "last_login",
        ]
        read_only_fields = ["id", "role", "is_active", "date_joined", "last_login"]


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "phone_number", "avatar"]


class UpgradeToSellerSerializer(serializers.Serializer):
    shop_name = serializers.CharField(max_length=255)
    shop_description = serializers.CharField(required=False, allow_blank=True)
    region = serializers.CharField(max_length=128)
    district = serializers.CharField(required=False, allow_blank=True)
    address = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        user: User = self.context["request"].user
        if user.role == UserRole.SELLER:
            raise serializers.ValidationError("User is already a seller.")
        return attrs

    def save(self, **kwargs) -> SellerProfile:
        user: User = self.context["request"].user
        data = self.validated_data
        seller = SellerProfile.objects.create(
            user=user,
            shop_name=data["shop_name"],
            shop_description=data.get("shop_description", ""),
            region=data["region"],
            district=data.get("district", ""),
            address=data.get("address", ""),
        )
        user.role = UserRole.SELLER
        user.save(update_fields=["role"])
        return seller

