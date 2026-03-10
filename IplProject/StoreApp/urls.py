from django.urls import path
from . import views

urlpatterns = [
    path('products/add/', views.ProductCreateView.as_view(), name='add_product'),
    path('products/', views.ProductListView.as_view(), name='list_products'),
    path('products/<int:pk>', views.ProductDetailView.as_view(), name='product_details'),
    path('products/edit/<int:pk>', views.ProductUpdateView.as_view(), name='edit_product'),
    path('products/delete/<int:pk>', views.ProductDeleteView.as_view(), name='delete_product'), 
    path('reviews-add/', views.ReviewCreateView.as_view(), name='add_review'),
    path('reviews-list/', views.ReviewListView.as_view(), name='list_reviews'),
    path('reviews-edit/<int:pk>', views.ReviewUpdateView.as_view(), name='edit_review'),
    path('reviews-delete/<int:pk>', views.ProductDeleteView.as_view(), name='delete_review'), 

]