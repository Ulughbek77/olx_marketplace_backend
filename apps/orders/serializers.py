from __future__ import annotations

from rest_framework import serializers

from apps.core.constants import OrderStatus, ProductStatus
from apps.orders.models import Order
from apps.products.models import Product
from apps.products.serializers import ProductListSerializer
from apps.sellers.serializers import SellerSerializer


class OrderSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    seller = SellerSerializer(read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "product",
            "buyer",
            "seller",
            "final_price",
            "status",
            "meeting_location",
            "meeting_time",
            "notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["buyer", "seller", "created_at", "updated_at"]


class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["product", "final_price", "meeting_location", "meeting_time", "notes"]

    def validate_product(self, product: Product) -> Product:
        if product.status != ProductStatus.ACTIVE:
            raise serializers.ValidationError("Only active products can be ordered.")
        return product

    def create(self, validated_data):
        user = self.context["request"].user
        product: Product = validated_data["product"]
        order = Order.objects.create(
            product=product,
            buyer=user,
            seller=product.seller,
            final_price=validated_data["final_price"],
            meeting_location=validated_data.get("meeting_location", ""),
            meeting_time=validated_data.get("meeting_time"),
            notes=validated_data.get("notes", ""),
        )
        return order


class OrderUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["status", "meeting_location", "meeting_time", "notes"]

    def validate_status(self, value: str) -> str:
        if value not in OrderStatus.values:
            raise serializers.ValidationError("Invalid status.")
        return value

