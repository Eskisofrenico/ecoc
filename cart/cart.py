from decimal import Decimal
from products.models import Product


class Cart:
    """Carrito de compras basado en sesiones"""
    
    def __init__(self, request):
        """Inicializar el carrito"""
        self.session = request.session
        cart = self.session.get('cart')
        
        if not cart:
            # Guardar un carrito vacío en la sesión
            cart = self.session['cart'] = {}
        
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        """Agregar un producto al carrito o actualizar su cantidad"""
        product_id = str(product.id)
        
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price)
            }
        
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        
        self.save()

    def save(self):
        """Marcar la sesión como modificada"""
        self.session.modified = True

    def remove(self, product):
        """Eliminar un producto del carrito"""
        product_id = str(product.id)
        
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """Iterar sobre los items del carrito y obtener los productos de la BD"""
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        
        for product in products:
            cart[str(product.id)]['product'] = product
        
        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def __len__(self):
        """Contar todos los items en el carrito"""
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_quantity(self):
        """Obtener la cantidad total de items en el carrito"""
        return self.__len__()

    def get_total_price(self):
        """Calcular el costo total del carrito"""
        return sum(
            Decimal(item['price']) * item['quantity'] 
            for item in self.cart.values()
        )

    def clear(self):
        """Limpiar el carrito"""
        del self.session['cart']
        self.save()
