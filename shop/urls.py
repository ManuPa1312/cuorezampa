from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.home, name='home'),
    path('prodotti/', views.product_list, name='product_list'),
    path('categoria/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('prodotto/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cerca/', views.search, name='search'),
]
