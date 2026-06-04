# products/urls.py — KAN KALIYA KU JIRO
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('dalab/<int:pk>/', views.order_create, name='order_create'),
    path('guul/<int:pk>/', views.order_success, name='order_success'),
]