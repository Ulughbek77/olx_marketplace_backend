from __future__ import annotations

from rest_framework import serializers

from apps.categories.models import Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "parent",
            "icon",
            "description",
            "is_active",
            "order_num",
            "created_at",
            "updated_at",
        ]

