from django.urls import path

from apps.categories.views import (
    CategoryDetailView,
    CategoryListView,
    CategoryProductsListView,
)

urlpatterns = [
    path("", CategoryListView.as_view(), name="category-list"),
    path("<slug:slug>/", CategoryDetailView.as_view(), name="category-detail"),
    path(
        "<slug:slug>/products/",
        CategoryProductsListView.as_view(),
        name="category-products",
    ),
]

