from __future__ import annotations

from rest_framework import generics

from apps.sellers.models import SellerProfile
from apps.sellers.serializers import SellerProductSerializer, SellerSerializer


class SellerDetailView(generics.RetrieveAPIView):
    queryset = SellerProfile.objects.select_related("user")
    serializer_class = SellerSerializer


class SellerProductsListView(generics.ListAPIView):
    serializer_class = SellerProductSerializer

    def get_queryset(self):
        seller_id = self.kwargs["pk"]
        return (
            SellerProfile.objects.get(pk=seller_id)
            .products.select_related("category")
            .all()
        )

