from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """Perfil extendido de usuario con información adicional"""
    
    USER_TYPE_CHOICES = [
        ('persona_natural', 'Persona Natural'),
        ('empresa', 'Empresa'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='persona_natural')
    
    # Campos comunes
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, default='Chile')
    postal_code = models.CharField(max_length=10, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    
    # Campos para Persona Natural
    rut = models.CharField(max_length=12, blank=True, help_text='RUT sin puntos, con guión y dígito verificador')
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    
    # Campos para Empresa
    razon_social = models.CharField(max_length=200, blank=True, help_text='Razón social de la empresa')
    rut_empresa = models.CharField(max_length=12, blank=True, help_text='RUT de la empresa sin puntos, con guión y dígito verificador')
    giro = models.CharField(max_length=200, blank=True, help_text='Giro comercial')
    contacto_nombre = models.CharField(max_length=200, blank=True, help_text='Nombre del contacto en la empresa')
    contacto_cargo = models.CharField(max_length=100, blank=True, help_text='Cargo del contacto')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.user.username} Profile'

    class Meta:
        verbose_name = 'Perfil de Usuario'
        verbose_name_plural = 'Perfiles de Usuarios'


# Señales para crear perfil automáticamente
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.userprofile.save()
