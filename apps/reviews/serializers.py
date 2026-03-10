from __future__ import annotations

from django.db.models import Avg
from rest_framework import serializers

from apps.orders.models import Order
from apps.reviews.models import Review
from apps.sellers.models import SellerProfile


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = [
            "id",
            "order",
            "reviewer",
            "seller",
            "rating",
            "comment",
            "created_at",
        ]
        read_only_fields = ["reviewer", "seller", "created_at"]


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["order", "rating", "comment"]

    def validate_order(self, order: Order) -> Order:
        user = self.context["request"].user
        if order.buyer != user:
            raise serializers.ValidationError("You can only review your own orders.")
        if hasattr(order, "review"):
            raise serializers.ValidationError("Order already has a review.")
        return order

    def create(self, validated_data):
        user = self.context["request"].user
        order: Order = validated_data["order"]
        seller: SellerProfile = order.seller
        review = Review.objects.create(
            order=order,
            reviewer=user,
            seller=seller,
            rating=validated_data["rating"],
            comment=validated_data.get("comment", ""),
        )
        # Recalculate seller rating
        agg = seller.reviews.aggregate(avg_rating=Avg("rating"))
        seller.rating = agg["avg_rating"] or 0
        seller.save(update_fields=["rating"])
        return review

