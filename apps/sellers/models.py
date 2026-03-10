from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.common.mixins import TimestampMixin


def shop_logo_upload_path(instance: "SellerProfile", filename: str) -> str:
    return f"sellers/{instance.user_id}/logos/{filename}"


class SellerProfile(TimestampMixin):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="seller_profile",
    )
    shop_name = models.CharField(max_length=255)
    shop_description = models.TextField(blank=True)
    shop_logo = models.ImageField(
        upload_to=shop_logo_upload_path,
        null=True,
        blank=True,
    )
    region = models.CharField(max_length=128)
    district = models.CharField(max_length=128, blank=True)
    address = models.CharField(max_length=255, blank=True)
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0,
        help_text="Average rating from reviews.",
    )
    total_sales = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Seller profile"
        verbose_name_plural = "Seller profiles"

    def __str__(self) -> str:
        return self.shop_name

