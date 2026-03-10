from django.urls import path

from apps.orders.views import OrderDetailUpdateView, OrderListCreateView

urlpatterns = [
    path("", OrderListCreateView.as_view(), name="order-list-create"),
    path("<int:pk>/", OrderDetailUpdateView.as_view(), name="order-detail"),
]

