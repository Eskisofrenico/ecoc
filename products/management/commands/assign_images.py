"""
Management command to assign images to products
"""
from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = 'Assign images to products based on their names'

    def handle(self, *args, **kwargs):
        self.stdout.write('=== Assigning Images to Products ===\n')
        
        # Mapeo de productos a imágenes
        image_mapping = {
            'Alcohol Gel Antibacterial 1L': 'products/alcohol-gel.webp',
            'Amonio Cuaternario 5L': 'products/amonio.webp',
            'Carpeta Archivador Oficio': 'products/carpetas-archivador.jpg',
            'Desinfectante Cloro 5L': 'products/desinfectante.webp',
            'Detergente Líquido Industrial 5L': 'products/detergente.jpg',
            'Detergente Liquido Industrial 5L': 'products/detergente.jpg',  # Por si tiene acento diferente
            'Escobillón Industrial': 'products/escobillon.png',
            'Guantes Nitrilo Caja x100': 'products/guantes.jpg',
            'Lentes de Seguridad': 'products/lentes.webp',
            'Limpiador Multiuso 1L': 'products/limpiador.webp',
            'Set Marcadores Permanentes x12': 'products/marcadores.jpg',
            'Mascarilla N95 Caja x20': 'products/mascarilla.jpg',
            'Platos Desechables 9" x50': 'products/platos.webp',
            'Resma Papel A4 500 hojas': 'products/rasma-papel.jpg',
            'Servilletas de Papel x500': 'products/servilletas.webp',
            'Vasos Desechables 7oz x100': 'products/vasos.webp',
        }
        
        updated_count = 0
        not_found = []
        
        for product_name, image_path in image_mapping.items():
            try:
                product = Product.objects.get(name=product_name)
                product.image = image_path
                product.image_url = ''  # Limpiar URL externa si existe
                product.save()
                self.stdout.write(self.style.SUCCESS(f'  [OK] {product_name} -> {image_path}'))
                updated_count += 1
            except Product.DoesNotExist:
                not_found.append(product_name)
                self.stdout.write(self.style.WARNING(f'  [!] Product not found: {product_name}'))
        
        self.stdout.write('\n' + '='*50)
        self.stdout.write(self.style.SUCCESS(f'\n[SUCCESS] Updated {updated_count} products'))
        
        if not_found:
            self.stdout.write(self.style.WARNING(f'\nNot found ({len(not_found)}):'))
            for name in not_found:
                self.stdout.write(f'  - {name}')
