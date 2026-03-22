from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q, Count
from .models import Category, Product


def product_list(request, category_slug=None):
    """
    Lista prodotti con filtri e ricerca
    """
    category = None
    categories = Category.objects.filter(active=True)
    products = Product.objects.filter(available=True)
    
    # Filtro per categoria
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug, active=True)
        products = products.filter(category=category)
    
    # Ricerca
    query = request.GET.get('q')
    if query:
        products = products.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query)
        )
    
    # Ordinamento
    sort = request.GET.get('sort', '-created_at')
    if sort in ['price', '-price', 'name', '-created_at']:
        products = products.order_by(sort)
    
    # Paginazione
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    products_page = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'categories': categories,
        'products': products_page,
        'query': query,
        'sort': sort,
    }
    return render(request, 'shop/product_list.html', context)


def product_detail(request, slug):
    """
    Dettaglio prodotto con recensioni
    """
    product = get_object_or_404(Product, slug=slug, available=True)
    
    # Prodotti correlati dalla stessa categoria
    related_products = Product.objects.filter(
        category=product.category,
        available=True
    ).exclude(id=product.id)[:4]
    
    # Recensioni approvate
    reviews = product.reviews.filter(approved=True).order_by('-created_at')
    
    context = {
        'product': product,
        'related_products': related_products,
        'reviews': reviews,
    }
    return render(request, 'shop/product_detail.html', context)


def home(request):
    """
    Homepage con prodotti in evidenza
    """
    featured_products = Product.objects.filter(
        featured=True, 
        available=True
    )[:6]
    
    categories = Category.objects.filter(active=True)[:6]
    
    # Prodotti più venduti (basato su ordini)
    # from django.db.models import Count
    # bestsellers = Product.objects.filter(available=True).annotate(
    #     order_count=Count('orderitem')
    # ).order_by('-order_count')[:6]
    
    latest_products = Product.objects.filter(available=True)[:8]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'latest_products': latest_products,
    }
    return render(request, 'shop/home.html', context)


def search(request):
    """
    Ricerca prodotti
    """
    query = request.GET.get('q', '')
    products = Product.objects.none()
    
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query) |
            Q(category__name__icontains=query),
            available=True
        ).distinct()
    
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    products_page = paginator.get_page(page_number)
    
    context = {
        'products': products_page,
        'query': query,
        'total': products.count(),
    }
    return render(request, 'shop/search.html', context)
