from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.common.mixins import TimestampMixin
from apps.core.constants import OrderStatus
from apps.products.models import Product
from apps.sellers.models import SellerProfile


class Order(TimestampMixin):
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="orders",
    )
    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders_as_buyer",
    )
    seller = models.ForeignKey(
        SellerProfile,
        on_delete=models.CASCADE,
        related_name="orders_as_seller",
    )
    final_price = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(
        max_length=16,
        choices=OrderStatus.choices,
        default=OrderStatus.WAITING,
    )
    meeting_location = models.CharField(max_length=255, blank=True)
    meeting_time = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"Order {self.id} for product {self.product_id}"

