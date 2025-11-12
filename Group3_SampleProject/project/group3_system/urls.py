from django.urls import path
from . import views

app_name = 'group3_system'

urlpatterns = [
    path('', views.product_list_view, name='product-list'),
]