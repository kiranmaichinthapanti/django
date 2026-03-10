from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import ProductForm, ReviewTableForm
from .models import Product, ReviewTable

# Create your views here.
class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'add_product.html'
    success_url = reverse_lazy('list_products')

class ProductListView(ListView):
    model = Product
    template_name = 'list-products.html'
    context_object_name = 'products'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'product-detail.html'
    context_object_name = 'product'

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'edit_product.html'
    success_url = reverse_lazy('list_products')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'delete_product_confirmation.html'
    success_url = reverse_lazy('list_products')

class ReviewCreateView(CreateView):
    model = ReviewTable
    form_class = ReviewTableForm
    template_name = 'add_review.html'
    success_url = reverse_lazy('list_reviews')

class ReviewListView(ListView):
    model = ReviewTable
    template_name = 'list_reviews.html'
    context_object_name = 'reviews'

class ReviewUpdateView(UpdateView):
    model = ReviewTable
    form_class = ReviewTableForm
    template_name = 'edit_review.html'
    success_url = reverse_lazy('list_reviews')

class ReviewDeleteView(DeleteView):
    model = Product
    template_name = 'delete_review_confirmation.html'
    success_url = reverse_lazy('list_reviews')

