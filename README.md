# ECOFOR Market

Sistema de e-commerce para la venta de insumos de aseo, papelería, productos químicos, EPP y productos desechables.

## Características

- 🛒 Carrito de compras con validación de stock
- 👤 Sistema de autenticación (Persona Natural y Empresa)
- 📦 Gestión de productos y categorías
- 💰 Formato de precios con separador de miles
- 🔒 Precios visibles solo para usuarios autenticados
- 📱 Diseño responsive

## Requisitos

- Python 3.8+
- Django 4.2+
- pip



2. Crear un entorno virtual:
```bash
python -m venv venv
```

3. Activar el entorno virtual:
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. Instalar dependencias:
```bash
pip install -r requirements.txt
```

5. Crear archivo `.env` en la raíz del proyecto:
```env
SECRET_KEY=tu-secret-key-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

6. Ejecutar migraciones:
```bash
python manage.py migrate
```

7. Crear un superusuario:
```bash
python manage.py createsuperuser
```

8. Ejecutar el servidor:
```bash
python manage.py runserver
```

## Estructura del Proyecto

```
ecofor-market/
├── accounts/          # Gestión de usuarios y autenticación
├── cart/              # Carrito de compras
├── core/              # Vistas principales y template tags
├── orders/           # Gestión de órdenes
├── products/          # Catálogo de productos
├── ecofor_project/    # Configuración del proyecto
├── media/             # Archivos subidos por usuarios
├── static/            # Archivos estáticos (CSS, JS, imágenes)
└── templates/         # Plantillas HTML
```

## Tecnologías Utilizadas

- Django 4.2
- Bootstrap 5
- SQLite (desarrollo)
- Pillow (manejo de imágenes)
- python-decouple (variables de entorno)

## Licencia

Este proyecto es privado.

