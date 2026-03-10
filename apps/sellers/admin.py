from __future__ import annotations

from django.contrib import admin

from apps.products.models import Product
from apps.sellers.models import SellerProfile


class ProductInline(admin.TabularInline):
    model = Product
    extra = 0
    fields = ("title", "category", "price", "status", "created_at")
    readonly_fields = ("created_at",)


@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    list_display = (
        "shop_name",
        "user",
        "region",
        "district",
        "rating",
        "total_sales",
        "created_at",
    )
    list_filter = ("region", "district")
    search_fields = ("shop_name", "user__username", "user__first_name", "user__last_name")
    inlines = [ProductInline]

