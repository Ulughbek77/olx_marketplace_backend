from __future__ import annotations

from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.core.constants import UserRole


def user_avatar_upload_path(instance: "User", filename: str) -> str:
    return f"users/{instance.id}/avatars/{filename}"


class User(AbstractUser):
    telegram_id = models.CharField(
        max_length=64,
        unique=True,
        null=True,
        blank=True,
        help_text="Telegram user identifier.",
    )
    phone_number = models.CharField(
        max_length=32,
        null=True,
        blank=True,
    )
    role = models.CharField(
        max_length=16,
        choices=UserRole.choices,
        default=UserRole.CUSTOMER,
    )
    avatar = models.ImageField(
        upload_to=user_avatar_upload_path,
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"

    @property
    def is_seller(self) -> bool:
        return self.role == UserRole.SELLER

