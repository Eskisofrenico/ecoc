"""
Management command to seed the database with sample products
Usage: python manage.py seed_products
"""
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from products.models import Category, Product
from io import BytesIO
from PIL import Image
import random


class Command(BaseCommand):
    help = 'Seed database with sample products and images'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database with products...')
        
        # Clear existing data (optional)
        self.stdout.write('Clearing existing products and categories...')
        Product.objects.all().delete()
        Category.objects.all().delete()
        
        # Create categories
        categories_data = [
            {
                'name': 'Insumos de Aseo',
                'description': 'Productos de limpieza profesional para todo tipo de superficies'
            },
            {
                'name': 'Papelería',
                'description': 'Artículos de oficina y escolares de alta calidad'
            },
            {
                'name': 'Productos Químicos',
                'description': 'Desinfectantes, detergentes y productos químicos especializados'
            },
            {
                'name': 'EPP',
                'description': 'Elementos de Protección Personal para seguridad laboral'
            },
            {
                'name': 'Productos Desechables',
                'description': 'Soluciones prácticas y higiénicas desechables'
            },
        ]
        
        categories = {}
        for cat_data in categories_data:
            category = Category.objects.create(**cat_data)
            categories[cat_data['name']] = category
            self.stdout.write(f'  [OK] Created category: {category.name}')
        
        # Products data
        products_data = [
            # Insumos de Aseo
            {
                'category': 'Insumos de Aseo',
                'name': 'Detergente Líquido Industrial 5L',
                'description': 'Detergente líquido concentrado para limpieza industrial. Alto poder desengrasante.',
                'price': 12990,
                'stock': 50,
                'is_featured': True
            },
            {
                'category': 'Insumos de Aseo',
                'name': 'Limpiador Multiuso 1L',
                'description': 'Limpiador multiuso para todo tipo de superficies. Aroma a limón.',
                'price': 3990,
                'stock': 100,
                'is_featured': False
            },
            {
                'category': 'Insumos de Aseo',
                'name': 'Escobillón Industrial',
                'description': 'Escobillón de cerdas duras para limpieza industrial.',
                'price': 5990,
                'stock': 30,
                'is_featured': False
            },
            
            # Papelería
            {
                'category': 'Papelería',
                'name': 'Resma Papel A4 500 hojas',
                'description': 'Papel bond blanco A4, 75g/m². Ideal para impresión y fotocopiado.',
                'price': 4990,
                'stock': 200,
                'is_featured': True
            },
            {
                'category': 'Papelería',
                'name': 'Carpeta Archivador Oficio',
                'description': 'Carpeta archivador tamaño oficio con palanca. Lomo ancho.',
                'price': 2990,
                'stock': 80,
                'is_featured': False
            },
            {
                'category': 'Papelería',
                'name': 'Set Marcadores Permanentes x12',
                'description': 'Set de 12 marcadores permanentes de colores variados.',
                'price': 6990,
                'stock': 45,
                'is_featured': False
            },
            
            # Productos Químicos
            {
                'category': 'Productos Químicos',
                'name': 'Desinfectante Cloro 5L',
                'description': 'Desinfectante a base de cloro. Elimina 99.9% de bacterias y virus.',
                'price': 8990,
                'stock': 60,
                'is_featured': True
            },
            {
                'category': 'Productos Químicos',
                'name': 'Alcohol Gel Antibacterial 1L',
                'description': 'Alcohol gel antibacterial 70%. Con glicerina para cuidado de manos.',
                'price': 7990,
                'stock': 150,
                'is_featured': True
            },
            {
                'category': 'Productos Químicos',
                'name': 'Amonio Cuaternario 5L',
                'description': 'Desinfectante de amonio cuaternario de quinta generación.',
                'price': 15990,
                'stock': 40,
                'is_featured': False
            },
            
            # EPP
            {
                'category': 'EPP',
                'name': 'Mascarilla N95 Caja x20',
                'description': 'Mascarillas N95 certificadas. Caja con 20 unidades.',
                'price': 19990,
                'stock': 100,
                'is_featured': True
            },
            {
                'category': 'EPP',
                'name': 'Guantes Nitrilo Caja x100',
                'description': 'Guantes de nitrilo desechables. Caja con 100 unidades. Talla M.',
                'price': 12990,
                'stock': 75,
                'is_featured': False
            },
            {
                'category': 'EPP',
                'name': 'Lentes de Seguridad',
                'description': 'Lentes de seguridad con protección UV. Anti-empañante.',
                'price': 4990,
                'stock': 50,
                'is_featured': False
            },
            
            # Productos Desechables
            {
                'category': 'Productos Desechables',
                'name': 'Vasos Desechables 7oz x100',
                'description': 'Vasos desechables de papel 7oz. Paquete con 100 unidades.',
                'price': 2990,
                'stock': 200,
                'is_featured': False
            },
            {
                'category': 'Productos Desechables',
                'name': 'Platos Desechables 9" x50',
                'description': 'Platos desechables de cartón 9 pulgadas. Paquete con 50 unidades.',
                'price': 3990,
                'stock': 150,
                'is_featured': False
            },
            {
                'category': 'Productos Desechables',
                'name': 'Servilletas de Papel x500',
                'description': 'Servilletas de papel blancas. Paquete con 500 unidades.',
                'price': 4990,
                'stock': 120,
                'is_featured': True
            },
        ]
        
        # Create products with placeholder images
        for product_data in products_data:
            category_name = product_data.pop('category')
            category = categories[category_name]
            
            product = Product.objects.create(
                category=category,
                **product_data
            )
            
            # Generate placeholder image
            img = self.create_placeholder_image(product.name)
            product.image.save(
                f'{product.slug}.png',
                ContentFile(img),
                save=True
            )
            
            self.stdout.write(f'  [OK] Created product: {product.name} (${product.price})')
        
        self.stdout.write(self.style.SUCCESS(f'\n[SUCCESS] Successfully created {len(categories_data)} categories and {len(products_data)} products!'))
    
    def create_placeholder_image(self, text):
        """Create a simple placeholder image with text"""
        # Create image
        width, height = 400, 400
        colors = [
            (26, 77, 46),    # Ecofor green
            (45, 122, 74),   # Ecofor light green
            (15, 51, 25),    # Ecofor dark green
        ]
        bg_color = random.choice(colors)
        
        img = Image.new('RGB', (width, height), color=bg_color)
        
        # Save to bytes
        img_io = BytesIO()
        img.save(img_io, format='PNG')
        img_io.seek(0)
        
        return img_io.read()
