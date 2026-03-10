from __future__ import annotations

from rest_framework import serializers

from apps.categories.serializers import CategorySerializer
from apps.products.models import Product, ProductImage
from apps.sellers.serializers import SellerSerializer


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ["id", "image", "order", "is_main", "created_at", "updated_at"]


class ProductListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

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
            "view_count",
            "favorite_count",
            "category",
            "created_at",
        ]


class ProductDetailSerializer(serializers.ModelSerializer):
    seller = SellerSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "seller",
            "category",
            "title",
            "description",
            "condition",
            "price",
            "price_type",
            "region",
            "district",
            "view_count",
            "favorite_count",
            "status",
            "created_at",
            "updated_at",
            "published_at",
            "expires_at",
            "images",
        ]


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "category",
            "title",
            "description",
            "condition",
            "price",
            "price_type",
            "region",
            "district",
        ]

