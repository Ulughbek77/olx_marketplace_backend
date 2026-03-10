from django.urls import path

from apps.sellers.views import SellerDetailView, SellerProductsListView

urlpatterns = [
    path("<int:pk>/", SellerDetailView.as_view(), name="seller-detail"),
    path(
        "<int:pk>/products/",
        SellerProductsListView.as_view(),
        name="seller-products",
    ),
]

