from django.shortcuts import render
from .models import Product

def product_list_view(request):
    """
    A view to display the list of products.
    """
    products = Product.objects.all()
    
    context = {
        'products': products
    }

    return render(request, 'index.html', context)