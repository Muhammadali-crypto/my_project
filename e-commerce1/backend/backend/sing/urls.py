from django.urls import path
from .views import (
    ProductListAPIView, 
    send_product_data, 
    register_user,
    RegisterAPIView,
    LoginAPIView,
    LogoutAPIView,
    UserProfileAPIView
)

urlpatterns = [
    path('products/', ProductListAPIView.as_view(), name='product-list'),
    path('send-product/', send_product_data, name='send-product'),
    path('register/', register_user, name='register-user'),
    path('auth/register/', RegisterAPIView.as_view(), name='auth-register'),
    path('auth/login/', LoginAPIView.as_view(), name='auth-login'),
    path('auth/logout/', LogoutAPIView.as_view(), name='auth-logout'),
    path('auth/profile/', UserProfileAPIView.as_view(), name='auth-profile'),
]
