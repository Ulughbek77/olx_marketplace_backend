from __future__ import annotations

from rest_framework import generics, permissions, status
from rest_framework.request import Request
from rest_framework.response import Response

from apps.sellers.models import SellerProfile
from apps.users.serializers import (
    UpgradeToSellerSerializer,
    UserSerializer,
    UserUpdateSerializer,
)


class MeRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

    def get_serializer_class(self):
        if self.request.method in ("PATCH", "PUT"):
            return UserUpdateSerializer
        return UserSerializer


class UpgradeToSellerView(generics.GenericAPIView):
    serializer_class = UpgradeToSellerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request: Request, *args, **kwargs) -> Response:
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        seller: SellerProfile = serializer.save()
        return Response(
            {
                "id": seller.id,
                "shop_name": seller.shop_name,
                "region": seller.region,
                "district": seller.district,
            },
            status=status.HTTP_201_CREATED,
        )

