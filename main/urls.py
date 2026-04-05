from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("catalog/", views.catalog, name="catalog"),
    path("product/<int:product_id>/", views.product_detail, name="product_detail"),
    path("cart/", views.cart, name="cart"),
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/change/<int:product_id>/<str:action>/", views.change_cart_qty, name="change_cart_qty"),
    path("cart/remove/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
]