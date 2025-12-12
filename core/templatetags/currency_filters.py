from django import template
from decimal import Decimal

register = template.Library()


@register.filter(name='currency')
def currency(value):
    """
    Formatea un número como moneda chilena con punto como separador de miles.
    Redondea a entero y formatea con punto como separador de miles.
    Ejemplo: 4990 -> "4.990", 19990 -> "19.990", 4990.5 -> "4.991"
    """
    if value is None:
        return "0"
    
    try:
        # Convertir a float primero para manejar Decimal y otros tipos
        if isinstance(value, str):
            # Remover puntos y comas que puedan estar
            value = value.replace('.', '').replace(',', '')
            num = round(float(value))
        elif isinstance(value, Decimal):
            num = round(float(value))
        else:
            num = round(float(value))
        
        # Formatear con punto como separador de miles
        return f"{int(num):,}".replace(",", ".")
    except (ValueError, TypeError):
        return str(value)

