from __future__ import annotations

from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response

from apps.core.constants import ProductStatus
from apps.products.filters import ProductFilter
from apps.products.models import Product
from apps.products.permissions import IsProductOwner, IsSellerOrReadOnly
from apps.products.serializers import (
    ProductCreateUpdateSerializer,
    ProductDetailSerializer,
    ProductListSerializer,
)


class ProductViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Product.objects.select_related("seller", "category").all()
    filterset_class = ProductFilter
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "price", "view_count", "favorite_count"]
    permission_classes = [IsSellerOrReadOnly & IsProductOwner | IsSellerOrReadOnly]

    def get_serializer_class(self):
        if self.action in ["list"]:
            return ProductListSerializer
        if self.action in ["retrieve"]:
            return ProductDetailSerializer
        if self.action in ["create", "update", "partial_update"]:
            return ProductCreateUpdateSerializer
        return ProductDetailSerializer

    def perform_create(self, serializer):
        user = self.request.user
        seller_profile = getattr(user, "seller_profile", None)
        serializer.save(seller=seller_profile)

    @action(
        methods=["post"],
        detail=True,
        permission_classes=[IsAuthenticated, IsProductOwner],
    )
    def publish(self, request: Request, pk=None) -> Response:
        product = self.get_object()
        product.publish()
        return Response({"status": ProductStatus.ACTIVE}, status=status.HTTP_200_OK)

    @action(
        methods=["post"],
        detail=True,
        permission_classes=[IsAuthenticated, IsProductOwner],
    )
    def archive(self, request: Request, pk=None) -> Response:
        product = self.get_object()
        product.status = ProductStatus.ARCHIVED
        product.save(update_fields=["status", "updated_at"])
        return Response({"status": ProductStatus.ARCHIVED}, status=status.HTTP_200_OK)

    @action(
        methods=["post"],
        detail=True,
        permission_classes=[IsAuthenticated, IsProductOwner],
    )
    def sold(self, request: Request, pk=None) -> Response:
        product = self.get_object()
        product.status = ProductStatus.SOLD
        product.save(update_fields=["status", "updated_at"])
        return Response({"status": ProductStatus.SOLD}, status=status.HTTP_200_OK)

