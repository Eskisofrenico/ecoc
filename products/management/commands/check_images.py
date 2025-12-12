"""
Management command to check product image URLs
"""
from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = 'Check product image URLs'

    def handle(self, *args, **kwargs):
        self.stdout.write('=== Checking Product Image URLs ===\n')
        
        products = Product.objects.all()
        
        for product in products:
            self.stdout.write(f'\nProduct: {product.name}')
            self.stdout.write(f'  - image: {product.image}')
            self.stdout.write(f'  - image_url: {product.image_url}')
            self.stdout.write(f'  - get_image_url: {product.get_image_url}')
            
            if product.get_image_url:
                self.stdout.write(self.style.SUCCESS('  [OK] Has image'))
            else:
                self.stdout.write(self.style.WARNING('  [!] No image'))
        
        self.stdout.write('\n' + '='*50)
