from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from products.models import Product
from .cart import Cart


@require_POST
def cart_add(request, product_id):
    """Agregar producto al carrito"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id, is_available=True)
    quantity = int(request.POST.get('quantity', 1))
    
    # Validar que haya stock disponible
    if product.stock <= 0:
        messages.error(request, f'"{product.name}" no tiene stock disponible.')
        return redirect(request.META.get('HTTP_REFERER', 'core:home'))
    
    # Obtener la cantidad actual en el carrito
    product_id_str = str(product.id)
    current_cart_quantity = cart.cart.get(product_id_str, {}).get('quantity', 0)
    
    # Validar que la cantidad total no exceda el stock
    total_quantity = current_cart_quantity + quantity
    if total_quantity > product.stock:
        available = product.stock - current_cart_quantity
        if available > 0:
            messages.warning(request, f'Solo hay {available} unidades disponibles de "{product.name}". Se agregaron {available} unidades al carrito.')
            quantity = available
        else:
            messages.error(request, f'Ya tienes la cantidad máxima disponible de "{product.name}" en el carrito.')
            return redirect(request.META.get('HTTP_REFERER', 'core:home'))
    
    # Validar que la cantidad sea positiva
    if quantity <= 0:
        messages.error(request, 'La cantidad debe ser mayor a cero.')
        return redirect(request.META.get('HTTP_REFERER', 'core:home'))
    
    cart.add(product=product, quantity=quantity)
    total_quantity = cart.get_total_quantity()
    messages.success(request, f'"{product.name}" agregado al carrito. (Total: {total_quantity} items)')
    
    # Redirigir a la página anterior
    return redirect(request.META.get('HTTP_REFERER', 'core:home'))


@require_POST
def cart_remove(request, product_id):
    """Eliminar producto del carrito"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart:cart_detail')


def cart_detail(request):
    """Vista del detalle del carrito"""
    cart = Cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})
