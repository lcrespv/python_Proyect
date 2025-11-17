from django import forms
from .models import Articulo, Proveedor, Categoria, MovimientoInventario


class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = ['codigo', 'nombre', 'descripcion', 'precio_compra', 'precio_venta', 'stock', 'categoria', 'proveedor']

        labels = {
            'codigo': 'Código del Producto',
            'nombre': 'Nombre del Producto',
            'descripcion': 'Descripción',
            'precio_compra': 'Costo de Adquisición',
            'precio_venta': 'Precio al Público',
            'stock': 'Cantidad en Stock',
            'categoria': 'Categoría (Relación)',
            'proveedor': 'Proveedor (Relación)',
        }
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Código único del artículo'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del artículo'}),
            'descripcion': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Detalles del producto'}),
            'precio_compra': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'precio_venta': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
        }

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ['nombre', 'gmail', 'telefono', 'direccion']

        labels = {
            'nombre': 'Nombre del Proveedor',
            'gmail': 'Correo Electrónico',
            'telefono': 'Teléfono',
            'direccion': 'Dirección',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del proveedor'}),
            'gmail': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Dirección completa'}),
        }

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']

        labels = {
            'nombre': 'Nombre de la Categoría',
            'descripcion': 'Descripción',
        }

        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la categoría'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descripción opcional'}),
        }


class MovimientoForm(forms.ModelForm):
    class Meta:
        model = MovimientoInventario
        # OJO: como pones el tipo en la vista, no lo muestro en el form
        fields = ['articulo', 'cantidad', 'proveedor']

        labels = {
            'articulo': 'Artículo',
            'cantidad': 'Cantidad (mínimo 1)',
            'proveedor': 'Proveedor / Cliente (opcional)',
        }

        widgets = {
            'articulo': forms.Select(attrs={'class': 'form-control'}),
            'cantidad': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'placeholder': 'Ingrese una cantidad positiva'
            }),
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']
        if cantidad < 1:
            raise forms.ValidationError("La cantidad debe ser mayor a cero.")
        return cantidad

