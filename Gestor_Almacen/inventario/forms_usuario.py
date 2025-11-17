from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import Usuario
import datetime


class RegistroUsuarioForm(UserCreationForm):
    """
    Formulario personalizado para registro de usuarios
    """
    cedula = forms.CharField(
        max_length=10,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tu cédula (10 dígitos)'
        }),
        help_text='Cédula de identidad ecuatoriana válida'
    )
    
    nombres = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tus nombres'
        })
    )
    
    apellidos = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tus apellidos'
        })
    )
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'input-field',
            'placeholder': 'correo@ejemplo.com'
        }),
        help_text='Correo electrónico único'
    )
    
    telefono = forms.CharField(
        max_length=10,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': '0987654321'
        }),
        help_text='Teléfono de 10 dígitos'
    )
    
    fecha_nacimiento = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={
            'class': 'input-field',
            'type': 'date'
        }),
        help_text='Fecha de nacimiento'
    )
    
    direccion = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tu dirección completa',
            'rows': 3
        })
    )
    
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': 'Nombre de usuario'
        }),
        help_text='Requerido. 150 caracteres o menos. Solo letras, dígitos y @/./+/-/_'
    )
    
    password1 = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tu contraseña'
        }),
        help_text='Mínimo 8 caracteres. No puede ser muy común.'
    )
    
    password2 = forms.CharField(
        label='Confirmar Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'input-field',
            'placeholder': 'Confirma tu contraseña'
        }),
        help_text='Ingresa la misma contraseña para verificación'
    )
    
    class Meta:
        model = Usuario
        fields = ('username', 'cedula', 'nombres', 'apellidos', 'email', 
                  'telefono', 'fecha_nacimiento', 'direccion', 'password1', 'password2')
    
    def clean_cedula(self):
        cedula = self.cleaned_data.get('cedula')
        if cedula and Usuario.objects.filter(cedula=cedula).exists():
            raise ValidationError('Esta cédula ya está registrada.')
        return cedula
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and Usuario.objects.filter(email=email).exists():
            raise ValidationError('Este correo electrónico ya está registrado.')
        return email
    
    def clean_telefono(self):
        telefono = self.cleaned_data.get('telefono')
        if telefono and not telefono.isdigit():
            raise ValidationError('El teléfono debe contener solo números.')
        if telefono and len(telefono) != 10:
            raise ValidationError('El teléfono debe tener exactamente 10 dígitos.')
        return telefono
    
    def clean_fecha_nacimiento(self):
        fecha = self.cleaned_data.get('fecha_nacimiento')
        if fecha:
            hoy = datetime.date.today()
            edad = hoy.year - fecha.year - ((hoy.month, hoy.day) < (fecha.month, fecha.day))
            if edad < 18:
                raise ValidationError('Debes ser mayor de 18 años para registrarte.')
            if edad > 120:
                raise ValidationError('Fecha de nacimiento no válida.')
        return fecha


class EditarPerfilForm(forms.ModelForm):
    """
    Formulario para editar el perfil de usuario (sin cambiar username ni cédula)
    """
    nombres = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tus nombres'
        })
    )
    
    apellidos = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tus apellidos'
        })
    )
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'input-field',
            'placeholder': 'correo@ejemplo.com'
        })
    )
    
    telefono = forms.CharField(
        max_length=10,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'input-field',
            'placeholder': '0987654321'
        })
    )
    
    fecha_nacimiento = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={
            'class': 'input-field',
            'type': 'date'
        })
    )
    
    direccion = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'input-field',
            'placeholder': 'Ingresa tu dirección completa',
            'rows': 3
        })
    )
    
    class Meta:
        model = Usuario
        fields = ('nombres', 'apellidos', 'email', 'telefono', 'fecha_nacimiento', 'direccion')
    
    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and Usuario.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise ValidationError('Este correo electrónico ya está en uso por otro usuario.')
        return email
    
    def clean_telefono(self):
        telefono = self.cleaned_data.get('telefono')
        if telefono and not telefono.isdigit():
            raise ValidationError('El teléfono debe contener solo números.')
        if telefono and len(telefono) != 10:
            raise ValidationError('El teléfono debe tener exactamente 10 dígitos.')
        return telefono

