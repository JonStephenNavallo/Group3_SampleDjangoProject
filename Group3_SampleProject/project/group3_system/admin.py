from django.contrib import admin
from .models import Product 

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Product model.
    """
    list_display = ('title', 'price', 'image')
    search_fields = ('title', 'description')