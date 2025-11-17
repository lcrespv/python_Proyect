from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator


def validar_cedula_ecuatoriana(cedula):
    """
    Valida que la cédula ecuatoriana sea correcta según el algoritmo oficial
    """
    if len(cedula) != 10:
        raise ValidationError('La cédula debe tener 10 dígitos')
    
    if not cedula.isdigit():
        raise ValidationError('La cédula debe contener solo números')
    
    # Validar que los dos primeros dígitos correspondan a una provincia válida (01-24)
    provincia = int(cedula[0:2])
    if provincia < 1 or provincia > 24:
        raise ValidationError('Los dos primeros dígitos no corresponden a una provincia válida')
    
    # Validar el dígito verificador
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    
    for i in range(9):
        valor = int(cedula[i]) * coeficientes[i]
        if valor >= 10:
            valor -= 9
        suma += valor
    
    resultado = suma % 10
    if resultado == 0:
        digito_verificador = 0
    else:
        digito_verificador = 10 - resultado
    
    if digito_verificador != int(cedula[9]):
        raise ValidationError('La cédula no es válida')


# Modelo de Usuario Personalizado
class Usuario(AbstractUser):
    """
    Modelo de usuario personalizado con campos adicionales
    """
    # Validador para teléfono (10 dígitos)
    telefono_validator = RegexValidator(
        regex=r'^\d{10}$',
        message='El teléfono debe tener exactamente 10 dígitos numéricos.'
    )
    
    # Campos personalizados
    cedula = models.CharField(max_length=10, unique=True,validators=[validar_cedula_ecuatoriana],verbose_name='Cédula', help_text='Cédula de identidad ecuatoriana (10 dígitos)')
    nombres = models.CharField( max_length=100,verbose_name='Nombres')
    apellidos = models.CharField( max_length=100,verbose_name='Apellidos' )
    telefono = models.CharField( max_length=10,validators=[telefono_validator],verbose_name='Teléfono')
    fecha_nacimiento = models.DateField(verbose_name='Fecha de Nacimiento')
    direccion = models.TextField(verbose_name='Dirección') 
    # El campo email ya existe en AbstractUser pero lo hacemos obligatorio y único
    email = models.EmailField( unique=True,verbose_name='Correo Electrónico')
    
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
    
    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.username})"
    
    def get_full_name(self):
        return f"{self.nombres} {self.apellidos}"


# Modelo para la tabla 'Categoría'
class Categoria(models.Model):
    # Validador para que el nombre solo contenga letras y espacios
    nombre_validator = RegexValidator(regex=r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$',message='El nombre solo puede contener letras y espacios.' )
    nombre = models.CharField( max_length=100, unique=True,validators=[nombre_validator])
    descripcion = models.TextField(blank=True,  null=True,)

    def __str__(self):
        return self.nombre

# Modelo para la tabla 'Proveedor'
class Proveedor(models.Model):
    # Validador para que el teléfono tenga exactamente 10 dígitos
    telefono_validator = RegexValidator(regex=r'^\d{10}$',message='El teléfono debe tener exactamente 10 dígitos numéricos.')
    nombre = models.CharField(max_length=200, unique=True)
    gmail = models.CharField(max_length=100, blank=True, null=True)
    telefono = models.CharField(max_length=10, blank=True, null=True )
    direccion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

# Mantenimiento Principal: Artículo
class Articulo(models.Model):
    codigo = models.CharField(max_length=100, unique=True, verbose_name="Codigo")
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    precio_compra = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    stock = models.IntegerField( default=0,validators=[MinValueValidator(0)])

    # Relaciones de Llave Foránea con related_name
    # Permite acceder a los artículos de una categoría/proveedor: categoria.articulos_categoria.all()
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, related_name='articulos_categoria')
    proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, related_name='articulos_proveedor')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
    
    #Modelo para la tabla Stock
class MovimientoInventario(models.Model):
    TIPO_CHOICES = [
        ('ENTRADA', 'Entrada'),
        ('SALIDA', 'Salida'),
        ]
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT, related_name='movimientos_inventario')
    proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, blank=True)
    tipo_movimiento = models.CharField(max_length=10, choices=TIPO_CHOICES)
    cantidad = models.IntegerField(validators=[MinValueValidator(1)])
    fecha = models.DateTimeField(auto_now_add=True)
    usuario_responsable = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.tipo_movimiento} de {self.cantidad} de {self.articulo.nombre}"