from django.urls import path
from store import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product-register/', views.product_register, name='product_register'),
    path('product-list/', views.product_list, name='product_list'),
    path('product-details/<int:id>/', views.product_details, name='product_details')
]