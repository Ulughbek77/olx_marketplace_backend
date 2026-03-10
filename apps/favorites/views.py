from __future__ import annotations

from rest_framework import generics, permissions

from apps.favorites.models import Favorite
from apps.favorites.serializers import FavoriteCreateSerializer, FavoriteSerializer


class FavoriteListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user).select_related("product")

    def get_serializer_class(self):
        if self.request.method == "POST":
            return FavoriteCreateSerializer
        return FavoriteSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FavoriteDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = Favorite.objects.all()

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)

