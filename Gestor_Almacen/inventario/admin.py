from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Categoria, Proveedor, Articulo, Usuario


# Configuración personalizada para el modelo Usuario
class UsuarioAdmin(UserAdmin):
    model = Usuario
    list_display = ['username', 'email', 'cedula', 'nombres', 'apellidos', 'telefono', 'is_staff']
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'fecha_nacimiento']
    search_fields = ['username', 'email', 'cedula', 'nombres', 'apellidos']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Información Personal Adicional', {
            'fields': ('cedula', 'nombres', 'apellidos', 'telefono', 'fecha_nacimiento', 'direccion')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Información Personal Adicional', {
            'fields': ('cedula', 'nombres', 'apellidos', 'email', 'telefono', 'fecha_nacimiento', 'direccion')
        }),
    )


# Registra tus modelos para que aparezcan en el panel de administración.
admin.site.register(Usuario, UsuarioAdmin)
admin.site.register(Categoria)
admin.site.register(Proveedor)
admin.site.register(Articulo)