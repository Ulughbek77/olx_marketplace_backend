from __future__ import annotations

from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.categories.models import Category
from apps.common.mixins import TimestampMixin
from apps.core.constants import (
    PriceType,
    ProductCondition,
    ProductStatus,
)
from apps.sellers.models import SellerProfile


def product_image_upload_path(instance: "ProductImage", filename: str) -> str:
    return f"products/{instance.product_id}/images/{filename}"


class Product(TimestampMixin):
    seller = models.ForeignKey(
        SellerProfile,
        on_delete=models.CASCADE,
        related_name="products",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    condition = models.CharField(
        max_length=16,
        choices=ProductCondition.choices,
        default=ProductCondition.USED,
    )
    price = models.DecimalField(max_digits=12, decimal_places=2)
    price_type = models.CharField(
        max_length=16,
        choices=PriceType.choices,
        default=PriceType.FIXED,
    )
    region = models.CharField(max_length=128)
    district = models.CharField(max_length=128, blank=True)
    view_count = models.PositiveIntegerField(default=0)
    favorite_count = models.PositiveIntegerField(default=0)
    status = models.CharField(
        max_length=16,
        choices=ProductStatus.choices,
        default=ProductStatus.MODERATION,
    )
    published_at = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return self.title

    def publish(self) -> None:
        now = timezone.now()
        self.status = ProductStatus.ACTIVE
        self.published_at = now
        self.expires_at = now + timedelta(days=30)
        self.save(
            update_fields=[
                "status",
                "published_at",
                "expires_at",
                "updated_at",
            ]
        )


class ProductImage(TimestampMixin):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images",
    )
    image = models.ImageField(upload_to=product_image_upload_path)
    order = models.PositiveIntegerField(default=0)
    is_main = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Product image"
        verbose_name_plural = "Product images"
        ordering = ("order", "id")
        constraints = [
            models.UniqueConstraint(
                fields=["product"],
                condition=models.Q(is_main=True),
                name="unique_main_image_per_product",
            ),
        ]

    def __str__(self) -> str:
        return f"Image for {self.product_id}"

