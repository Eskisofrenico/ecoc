from django.shortcuts import render
from products.models import Product


def home(request):
    """Vista de la página principal"""
    featured_products = Product.objects.filter(is_featured=True, is_available=True)[:6]
    return render(request, 'core/home.html', {'featured_products': featured_products})


def about(request):
    """Vista de la página Acerca de"""
    return render(request, 'core/about.html')


def contact(request):
    """Vista de la página de contacto"""
    return render(request, 'core/contact.html')
