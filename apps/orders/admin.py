from __future__ import annotations

from django.contrib import admin

from apps.orders.models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product",
        "buyer",
        "seller",
        "final_price",
        "status",
        "meeting_time",
        "created_at",
    )
    list_filter = ("status", "created_at")
    search_fields = (
        "product__title",
        "buyer__username",
        "seller__shop_name",
    )

