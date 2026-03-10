from django.shortcuts import render
from django.http import HttpResponse
from .models import Product

# Create your views here.
def home(request):
    return HttpResponse("Welcome to Product Store")

def product_register(request):
    if request.method == 'POST':
        product_name = request.POST.get('product_name')
        description = request.POST.get('description')
        selling_price = request.POST.get('selling_price')
        old_price= request.POST.get('old_price')
        rating = request.POST.get('rating')
        stock_status = request.POST.get('stock_status')
        product_image = request.FILES.get('product_image')
    
        Product.objects.create(
            product_name = product_name,
            description = description,
            selling_price = selling_price,
            old_price = old_price,
            rating = rating,
            stock_status = stock_status,
            product_image = product_image
        )
        return HttpResponse("Product registered Successfully!")

    else:
        return render(request, 'product_register.html')
    
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products':products})

def product_details(request,id):
    print("Product Id: ", id)
    product = Product.objects.get(id=id)
    return render(request, 'product_details.html',{'product':product})