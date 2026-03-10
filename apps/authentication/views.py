from __future__ import annotations

from rest_framework import generics, status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework_simplejwt.views import (
    TokenBlacklistView,
    TokenRefreshView,
)

from apps.authentication.serializers import (
    AuthUserSerializer,
    TelegramLoginSerializer,
)


class TelegramLoginView(generics.GenericAPIView):
    serializer_class = TelegramLoginSerializer
    authentication_classes: list = []
    permission_classes: list = []

    def post(self, request: Request, *args, **kwargs) -> Response:
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        user_data = AuthUserSerializer(instance=result["user"]).data
        return Response(
            {
                "access": result["access"],
                "refresh": result["refresh"],
                "user": user_data,
            },
            status=status.HTTP_200_OK,
        )


class JWTRefreshView(TokenRefreshView):
    """
    Wrapper around SimpleJWT's TokenRefreshView to keep URL structure consistent.
    """


class JWTLogoutView(TokenBlacklistView):
    """
    Uses SimpleJWT blacklist app to invalidate refresh tokens.
    """

