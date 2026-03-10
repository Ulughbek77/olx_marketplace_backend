from __future__ import annotations

from rest_framework import serializers

from apps.authentication.services import TelegramAuthService, TelegramLoginPayload
from apps.users.models import User


class TelegramLoginSerializer(serializers.Serializer):
    telegram_id = serializers.CharField()
    username = serializers.CharField(required=False, allow_blank=True)
    first_name = serializers.CharField(required=False, allow_blank=True)
    last_name = serializers.CharField(required=False, allow_blank=True)
    photo_url = serializers.URLField(required=False, allow_blank=True)

    def validate(self, attrs):
        if not attrs.get("telegram_id"):
            raise serializers.ValidationError("telegram_id is required.")
        return attrs

    def create(self, validated_data):
        payload: TelegramLoginPayload = {
            "telegram_id": validated_data["telegram_id"],
            "username": validated_data.get("username", ""),
            "first_name": validated_data.get("first_name", ""),
            "last_name": validated_data.get("last_name", ""),
            "photo_url": validated_data.get("photo_url"),
        }
        tokens = TelegramAuthService.login_or_register(payload)
        user = User.objects.get(telegram_id=payload["telegram_id"])
        return {
            "access": tokens.access,
            "refresh": tokens.refresh,
            "user": user,
        }


class AuthUserSerializer(serializers.ModelSerializer):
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

