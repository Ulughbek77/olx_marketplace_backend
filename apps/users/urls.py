from django.urls import path

from apps.users.views import MeRetrieveUpdateView, UpgradeToSellerView

urlpatterns = [
    path("me/", MeRetrieveUpdateView.as_view(), name="users-me"),
    path(
        "me/upgrade-to-seller/",
        UpgradeToSellerView.as_view(),
        name="users-upgrade-to-seller",
    ),
]

