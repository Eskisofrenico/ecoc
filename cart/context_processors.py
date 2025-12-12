from .cart import Cart


def cart(request):
    """Context processor para hacer el carrito disponible globalmente"""
    return {'cart': Cart(request)}
