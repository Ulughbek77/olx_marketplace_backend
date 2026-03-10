from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.common.mixins import TimestampMixin
from apps.products.models import Product


class Favorite(TimestampMixin):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="favorites",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="favorited_by",
    )

    class Meta:
        verbose_name = "Favorite"
        verbose_name_plural = "Favorites"
        constraints = [
            models.UniqueConstraint(
                fields=["user", "product"],
                name="unique_favorite_per_user_product",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.user_id} -> {self.product_id}"

