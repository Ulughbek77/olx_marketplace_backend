from __future__ import annotations

from django.contrib import admin

from apps.products.models import Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 0
    fields = ("image", "order", "is_main", "created_at")
    readonly_fields = ("created_at",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "seller",
        "category",
        "price",
        "price_type",
        "status",
        "region",
        "view_count",
        "favorite_count",
        "created_at",
    )
    list_filter = ("status", "condition", "price_type", "region", "category")
    search_fields = ("title", "description")
    readonly_fields = ("view_count", "favorite_count", "published_at", "expires_at")
    inlines = [ProductImageInline]


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ("product", "order", "is_main", "created_at")
    list_filter = ("is_main",)

