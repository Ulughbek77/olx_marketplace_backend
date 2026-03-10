from __future__ import annotations

from dataclasses import dataclass
from typing import TypedDict

from django.db import transaction
from rest_framework_simplejwt.tokens import RefreshToken

from apps.common.services import BaseService
from apps.core.constants import UserRole
from apps.users.models import User


class TelegramLoginPayload(TypedDict):
    telegram_id: str
    username: str
    first_name: str
    last_name: str
    photo_url: str | None


@dataclass
class AuthTokens:
    access: str
    refresh: str


class TelegramAuthService(BaseService):
    """
    Service responsible for handling Telegram-based authentication.
    """

    @staticmethod
    @transaction.atomic
    def login_or_register(payload: TelegramLoginPayload) -> AuthTokens:
        telegram_id = payload["telegram_id"]

        user, created = User.objects.get_or_create(
            telegram_id=telegram_id,
            defaults={
                "username": payload["username"] or telegram_id,
                "first_name": payload.get("first_name") or "",
                "last_name": payload.get("last_name") or "",
                "role": UserRole.CUSTOMER,
                "is_active": True,
            },
        )

        # For now we ignore photo_url; avatar upload can be implemented later.

        refresh = RefreshToken.for_user(user)
        return AuthTokens(
            access=str(refresh.access_token),
            refresh=str(refresh),
        )

