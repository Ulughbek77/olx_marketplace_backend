from __future__ import annotations

from rest_framework import serializers

from apps.products.models import Product
from apps.sellers.models import SellerProfile


class SellerSerializer(serializers.ModelSerializer):
    class Meta:
        model = SellerProfile
        fields = [
            "id",
            "shop_name",
            "shop_description",
            "shop_logo",
            "region",
            "district",
            "address",
            "rating",
            "total_sales",
            "created_at",
            "updated_at",
        ]


class SellerProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "title",
            "price",
            "price_type",
            "status",
            "region",
            "district",
            "created_at",
        ]

