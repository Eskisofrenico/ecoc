# Generated manually

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='userprofile',
            name='user_type',
            field=models.CharField(choices=[('persona_natural', 'Persona Natural'), ('empresa', 'Empresa')], default='persona_natural', max_length=20),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='rut',
            field=models.CharField(blank=True, help_text='RUT sin puntos, con guión y dígito verificador', max_length=12),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='first_name',
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='last_name',
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='razon_social',
            field=models.CharField(blank=True, help_text='Razón social de la empresa', max_length=200),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='rut_empresa',
            field=models.CharField(blank=True, help_text='RUT de la empresa sin puntos, con guión y dígito verificador', max_length=12),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='giro',
            field=models.CharField(blank=True, help_text='Giro comercial', max_length=200),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='contacto_nombre',
            field=models.CharField(blank=True, help_text='Nombre del contacto en la empresa', max_length=200),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='contacto_cargo',
            field=models.CharField(blank=True, help_text='Cargo del contacto', max_length=100),
        ),
    ]

