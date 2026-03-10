from django import forms
from .models import Product, ReviewTable

class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = '__all__'

class ReviewTableForm(forms.ModelForm):

    class Meta:
        model = ReviewTable
        fields = '__all__'