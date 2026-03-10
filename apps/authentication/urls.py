from django.urls import path

from apps.authentication.views import (
    JWTLogoutView,
    JWTRefreshView,
    TelegramLoginView,
)

urlpatterns = [
    path("telegram-login/", TelegramLoginView.as_view(), name="telegram-login"),
    path("refresh/", JWTRefreshView.as_view(), name="token-refresh"),
    path("logout/", JWTLogoutView.as_view(), name="token-logout"),
]

