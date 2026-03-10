from __future__ import annotations

from rest_framework import generics

from apps.categories.models import Category
from apps.categories.serializers import CategorySerializer
from apps.products.models import Product
from apps.products.serializers import ProductListSerializer


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer


class CategoryDetailView(generics.RetrieveAPIView):
    lookup_field = "slug"
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer


class CategoryProductsListView(generics.ListAPIView):
    serializer_class = ProductListSerializer

    def get_queryset(self):
        slug = self.kwargs["slug"]
        category = Category.objects.get(slug=slug, is_active=True)
        return Product.objects.filter(category=category)

