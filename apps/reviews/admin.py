from __future__ import annotations

from django.contrib import admin

from apps.reviews.models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "reviewer", "seller", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = (
        "reviewer__username",
        "seller__shop_name",
        "comment",
    )

