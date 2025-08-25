from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('shop_details/', views.shop_details, name='shop_details'),
    path('shop/', views.shop_right_sidebar, name='shop_right_sidebar'),
    path('wishlist/', views.wishlist, name='wishlist'),
]

