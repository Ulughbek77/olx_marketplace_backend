from __future__ import annotations

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from apps.orders.models import Order
from apps.users.models import User


class OrderInline(admin.TabularInline):
    model = Order
    fk_name = "buyer"
    extra = 0
    fields = ("product", "final_price", "status", "created_at")
    readonly_fields = ("product", "final_price", "status", "created_at")


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        "username",
        "first_name",
        "last_name",
        "phone_number",
        "role",
        "is_active",
        "is_staff",
        "date_joined",
    )
    list_filter = ("role", "is_active", "is_staff", "date_joined")
    search_fields = ("username", "first_name", "last_name", "phone_number", "telegram_id")
    ordering = ("-date_joined",)
    inlines = [OrderInline]

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (
            "Personal info",
            {"fields": ("first_name", "last_name", "email", "phone_number", "avatar")},
        ),
        ("Telegram", {"fields": ("telegram_id",)}),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                    "role",
                )
            },
        ),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

