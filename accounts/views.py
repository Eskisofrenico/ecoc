from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.contrib.auth.models import User
from .models import UserProfile


def register(request):
    """Vista de registro de usuarios"""
    if request.user.is_authenticated:
        return redirect('core:home')
    
    if request.method == 'POST':
        user_type = request.POST.get('user_type')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        phone = request.POST.get('phone', '')
        
        # Validaciones básicas
        if not user_type:
            messages.error(request, 'Por favor seleccione un tipo de cuenta.')
            return render(request, 'accounts/register.html')
        
        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return render(request, 'accounts/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'El nombre de usuario ya existe.')
            return render(request, 'accounts/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'El email ya está registrado.')
            return render(request, 'accounts/register.html')
        
        # Validaciones según tipo de usuario
        if user_type == 'persona_natural':
            rut = request.POST.get('rut', '').strip()
            first_name = request.POST.get('first_name', '').strip()
            last_name = request.POST.get('last_name', '').strip()
            
            if not rut or not first_name or not last_name:
                messages.error(request, 'Por favor complete todos los campos requeridos para Persona Natural.')
                return render(request, 'accounts/register.html')
            
        elif user_type == 'empresa':
            razon_social = request.POST.get('razon_social', '').strip()
            rut_empresa = request.POST.get('rut_empresa', '').strip()
            contacto_nombre = request.POST.get('contacto_nombre', '').strip()
            
            if not razon_social or not rut_empresa or not contacto_nombre:
                messages.error(request, 'Por favor complete todos los campos requeridos para Empresa.')
                return render(request, 'accounts/register.html')
        
        # Crear usuario
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        
        # Actualizar perfil con los datos adicionales
        profile = user.userprofile
        profile.user_type = user_type
        profile.phone = phone
        
        if user_type == 'persona_natural':
            profile.rut = request.POST.get('rut', '').strip()
            profile.first_name = request.POST.get('first_name', '').strip()
            profile.last_name = request.POST.get('last_name', '').strip()
            # Actualizar también los campos del User
            user.first_name = profile.first_name
            user.last_name = profile.last_name
        elif user_type == 'empresa':
            profile.razon_social = request.POST.get('razon_social', '').strip()
            profile.rut_empresa = request.POST.get('rut_empresa', '').strip()
            profile.giro = request.POST.get('giro', '').strip()
            profile.contacto_nombre = request.POST.get('contacto_nombre', '').strip()
            profile.contacto_cargo = request.POST.get('contacto_cargo', '').strip()
            # Para empresa, usar razón social como nombre
            user.first_name = profile.razon_social
        
        profile.save()
        user.save()
        
        login(request, user)
        messages.success(request, f'¡Bienvenido {username}! Tu cuenta ha sido creada exitosamente.')
        return redirect('core:home')
    
    return render(request, 'accounts/register.html')


def user_login(request):
    """Vista de login"""
    if request.user.is_authenticated:
        return redirect('core:home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido de nuevo, {user.username}!')
            
            # Redirigir a la página anterior o al home
            next_url = request.GET.get('next', 'core:home')
            return redirect(next_url)
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    
    return render(request, 'accounts/login.html')


def user_logout(request):
    """Vista de logout"""
    logout(request)
    messages.success(request, 'Has cerrado sesión exitosamente.')
    return redirect('core:home')


@login_required
def profile(request):
    """Vista del perfil de usuario"""
    user_profile = request.user.userprofile
    
    if request.method == 'POST':
        # Actualizar información del usuario
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        
        # Actualizar perfil
        user_profile.phone = request.POST.get('phone', '')
        user_profile.address = request.POST.get('address', '')
        user_profile.city = request.POST.get('city', '')
        user_profile.region = request.POST.get('region', '')
        user_profile.save()
        
        messages.success(request, 'Perfil actualizado exitosamente.')
        return redirect('accounts:profile')
    
    return render(request, 'accounts/profile.html', {'profile': user_profile})
