from __future__ import annotations

from rest_framework import generics, permissions

from apps.orders.models import Order
from apps.orders.serializers import (
    OrderCreateSerializer,
    OrderSerializer,
    OrderUpdateSerializer,
)


class OrderListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Order.objects.filter(buyer=user).select_related("product", "seller")

    def get_serializer_class(self):
        if self.request.method == "POST":
            return OrderCreateSerializer
        return OrderSerializer


class OrderDetailUpdateView(generics.RetrieveUpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = Order.objects.select_related("product", "seller")

    def get_queryset(self):
        user = self.request.user
        return Order.objects.filter(buyer=user)

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return OrderUpdateSerializer
        return OrderSerializer

