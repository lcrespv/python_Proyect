from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Count, Sum
from .models import Articulo, Proveedor, Categoria, Usuario, MovimientoInventario
from .forms import ArticuloForm, ProveedorForm, CategoriaForm, MovimientoForm
from .forms_usuario import RegistroUsuarioForm, EditarPerfilForm



# Vista para Home/Dashboard
@login_required
def home(request):
    # Estadísticas del inventario
    total_articulos = Articulo.objects.count()
    total_categorias = Categoria.objects.count()
    total_proveedores = Proveedor.objects.count()
    total_stock = Articulo.objects.aggregate(Sum('stock'))['stock__sum'] or 0
    
    # Artículos con bajo stock (menos de 10 unidades)
    articulos_bajo_stock = Articulo.objects.filter(stock__lt=10).count()
    
    # Últimos artículos agregados
    ultimos_articulos = Articulo.objects.order_by('-id')[:5]
    
    # Categorías más populares
    categorias_populares = Categoria.objects.annotate(
        total_articulos=Count('articulos_categoria')
    ).order_by('-total_articulos')[:5]
    
    context = {
        'total_articulos': total_articulos,
        'total_categorias': total_categorias,
        'total_proveedores': total_proveedores,
        'total_stock': total_stock,
        'articulos_bajo_stock': articulos_bajo_stock,
        'ultimos_articulos': ultimos_articulos,
        'categorias_populares': categorias_populares,
    }
    
    return render(request, 'home.html', context)


# Vista para Registro de Usuarios
def register(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Inicia sesión automáticamente después del registro
            messages.success(request, f'¡Bienvenido {user.get_full_name()}! Tu cuenta ha sido creada exitosamente.')
            return redirect('inventario:articulo_list')
    else:
        form = RegistroUsuarioForm()
    
    return render(request, 'registration/register.html', {'form': form})


# Vista para Ver Perfil de Usuario
@login_required
def perfil_usuario(request):
    return render(request, 'perfil.html', {'user': request.user})


# Vista para Editar Perfil de Usuario
@login_required
def editar_perfil(request):
    if request.method == 'POST':
        form = EditarPerfilForm(request.POST, instance=request.user, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Tu perfil ha sido actualizado exitosamente!')
            return redirect('perfil')
    else:
        form = EditarPerfilForm(instance=request.user, user=request.user)
    
    return render(request, 'editar_perfil.html', {'form': form})


# Vista para Listar Artículos (READ)
@login_required  # Equivalente a LoginRequiredMixin
def listar_articulos(request):
    # Select * from Articulo, listando todos los registros
    # Se añade select_related para optimizar la carga de Categoría y Proveedor
    articulos = Articulo.objects.all().select_related('categoria', 'proveedor')

    # El diccionario de contexto se nombra 'articulos' para coincidir con el template
    return render(request, "inventario/articulo_list.html",
                  {"articulos": articulos, "titulo": "Listado de Artículos"})


# Vista para Crear un Nuevo Artículo (CREATE)
@login_required
def crear_articulo(request):
    # Instanciamos el formulario, si es POST usamos request.POST
    form = ArticuloForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, f"El artículo '{form.cleaned_data['nombre']}' ha sido creado exitosamente.")
        # Redirige a la URL nombrada en inventario/urls.py
        return redirect("inventario:articulo_list")

        # En caso de GET o formulario inválido, renderiza la plantilla
    return render(request, "inventario/articulo_form.html",
                  {"form": form, "titulo": "Crear Nuevo Artículo"})


# Vista para Editar un Artículo Existente (UPDATE)
@login_required
def editar_articulo(request, pk):
    # Forma 1 de llamar a un registro de Artículo
    articulo = get_object_or_404(Articulo, pk=pk)

    # El formulario se inicializa con los datos del artículo (instance=articulo)
    form = ArticuloForm(request.POST or None, instance=articulo)

    if form.is_valid():
        form.save()  # Guarda los cambios sobre la instancia cargada
        messages.success(request, f"El artículo '{articulo.nombre}' ha sido actualizado correctamente.")
        return redirect("inventario:articulo_list")

    return render(request, "inventario/articulo_form.html",
                  {"form": form, "articulo": articulo, "titulo": "Editar Artículo"})


# Vista para Eliminar un Artículo (DELETE)
@login_required
def eliminar_articulo(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk)

    if request.method == "POST":
        nombre_articulo = articulo.nombre  # Captura el nombre antes de la eliminación
        articulo.delete()
        messages.error(request, f"El artículo '{nombre_articulo}' ha sido eliminado.")
        return redirect("inventario:articulo_list")

    # Muestra el template de confirmación (si es GET)
    return render(request, "inventario/articulo_delete.html",
                  {"articulo": articulo, "titulo": "Eliminar Artículo"})

###############################################################################################################################
# Vistas similares pueden ser creadas para el modelo Proveedor

# Vista para Listar Artículos (READ)
@login_required  # Equivalente a LoginRequiredMixin
def listar_proveedores(request):
    # Select * from Articulo, listando todos los registros
    # Se añade select_related para optimizar la carga de Categoría y Proveedor
    proveedores = Proveedor.objects.all()

    # El diccionario de contexto se nombra 'proveedores' para coincidir con el template
    return render(request, "Proveedores/Proveedor_list.html",
                  {"proveedores": proveedores, "titulo": "Listado de Proveedores"})

# Vista para Crear un Nuevo Artículo (CREATE)
@login_required
def crear_proveedor(request):
    # Instanciamos el formulario, si es POST usamos request.POST
    form = ProveedorForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, f"El proveedor '{form.cleaned_data['nombre']}' ha sido creado exitosamente.")
        # Redirige a la URL nombrada en inventario/urls.py
        return redirect("inventario:proveedor_list")

        # En caso de GET o formulario inválido, renderiza la plantilla
    return render(request, "Proveedores/Proveedor_form.html",
                  {"form": form, "titulo": "Crear Nuevo Proveedor"})


# Vista para Editar un Proveedor Existente (UPDATE)
@login_required
def editar_proveedor(request, pk):
    # Forma 1 de llamar a un registro de Artículo
    proveedor = get_object_or_404(Proveedor, pk=pk)

    # El formulario se inicializa con los datos del artículo (instance=articulo)
    form = ProveedorForm(request.POST or None, instance=proveedor)

    if form.is_valid():
        form.save()  # Guarda los cambios sobre la instancia cargada
        messages.success(request, f"El proveedor '{proveedor.nombre}' ha sido actualizado correctamente.")
        return redirect("inventario:proveedor_list")

    return render(request, "Proveedores/Proveedor_form.html",
                  {"form": form, "proveedor": proveedor, "titulo": "Editar Proveedor"})

# Vista para Eliminar un Proveedor (DELETE)
@login_required
def eliminar_proveedor(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)

    if request.method == "POST":
        nombre_proveedor = proveedor.nombre  # Captura el nombre antes de la eliminación
        proveedor.delete()
        messages.error(request, f"El proveedor '{nombre_proveedor}' ha sido eliminado.")
        return redirect("inventario:proveedor_list")

    # Muestra el template de confirmación (si es GET)
    return render(request, "Proveedores/Proveedores_delete.html",
                  {"proveedor": proveedor, "titulo": "Eliminar Proveedor"})

###############################################################################################################################
# ======== VISTAS DE CATEGORÍA ========
# LISTAR CATEGORÍAS
@login_required
def listar_categorias(request):
    categorias = Categoria.objects.all()

    return render(request, "categorias/categorias_list.html",
                  {"categorias": categorias, "titulo": "Listado de Categorías"})


# CREAR CATEGORÍA
@login_required
def crear_categoria(request):
    form = CategoriaForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, f"La categoría '{form.cleaned_data['nombre']}' ha sido creada exitosamente.")
        return redirect("inventario:categoria_list")

    return render(request, "categorias/categorias_form.html",
                  {"form": form, "titulo": "Crear Nueva Categoría"})


# EDITAR CATEGORÍA
@login_required
def editar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    form = CategoriaForm(request.POST or None, instance=categoria)

    if form.is_valid():
        form.save()
        messages.success(request, f"La categoría '{categoria.nombre}' ha sido actualizada correctamente.")
        return redirect("inventario:categoria_list")

    return render(request, "categorias/categorias_form.html",
                  {"form": form, "categoria": categoria, "titulo": "Editar Categoría"})


# ELIMINAR CATEGORÍA
@login_required
def eliminar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)

    if request.method == "POST":
        nombre_categoria = categoria.nombre
        categoria.delete()
        messages.error(request, f"La categoría '{nombre_categoria}' ha sido eliminada.")
        return redirect("inventario:categoria_list")

    return render(request, "categorias/categorias_delete.html",
                  {"categoria": categoria, "titulo": "Eliminar Categoría"})

########################################################################################################
# ======== VISTAS DE MOVIMIENTO DE INVENTARIO (ENTRADA / SALIDA) ========
########################################################################################################

# LISTAR MOVIMIENTOS (READ)
@login_required
def listar_movimientos(request):
    movimientos = MovimientoInventario.objects.all().select_related(
        'articulo', 'usuario_responsable'
    ).order_by('-fecha')

    return render(
        request,
        "movimiento/movimiento_list.html",   # 👈 CORREGIDO
        {"movimientos": movimientos, "titulo": "Historial de Movimientos de Stock"}
    )


# REGISTRAR ENTRADA
@login_required
def registrar_entrada(request):
    form = MovimientoForm(request.POST or None)

    if form.is_valid():
        movimiento = form.save(commit=False)
        movimiento.tipo_movimiento = 'ENTRADA'
        movimiento.usuario_responsable = request.user

        articulo = movimiento.articulo
        articulo.stock += movimiento.cantidad
        articulo.save()

        movimiento.save()

        messages.success(
            request,
            f"Entrada de {movimiento.cantidad} unidades de '{articulo.nombre}' registrada exitosamente."
        )
        return redirect("inventario:movimiento_list")

    return render(
        request,
        "movimiento/movimiento_entrada.html",    # 👈 CORREGIDO
        {"form": form, "titulo": "Registrar Entrada de Stock"}
    )


# REGISTRAR SALIDA
@login_required
def registrar_salida(request):
    form = MovimientoForm(request.POST or None)

    if form.is_valid():
        movimiento = form.save(commit=False)
        movimiento.tipo_movimiento = 'SALIDA'
        movimiento.usuario_responsable = request.user

        articulo = movimiento.articulo

        # Validar stock suficiente
        if movimiento.cantidad > articulo.stock:
            messages.error(
                request,
                f"No puedes retirar {movimiento.cantidad} unidades. Stock disponible: {articulo.stock}."
            )
            return render(
                request,
                "movimiento/movimiento_salida.html",   
                {"form": form, "titulo": "Registrar Salida de Stock"}
            )

        articulo.stock -= movimiento.cantidad
        articulo.save()
        movimiento.save()

        messages.success(
            request,
            f"Salida de {movimiento.cantidad} unidades de '{articulo.nombre}' registrada exitosamente."
        )
        return redirect("inventario:movimiento_list")

    return render(
        request,
        "movimiento/movimiento_salida.html",   # 👈 CORREGIDO
        {"form": form, "titulo": "Registrar Salida de Stock"}
    )


# ELIMINAR MOVIMIENTO
@login_required
def eliminar_movimiento(request, pk):
    movimiento = get_object_or_404(MovimientoInventario, pk=pk)

    if request.method == "POST":
        articulo = movimiento.articulo

        # Revertimos el stock
        if movimiento.tipo_movimiento == 'ENTRADA':
            articulo.stock -= movimiento.cantidad
        elif movimiento.tipo_movimiento == 'SALIDA':
            articulo.stock += movimiento.cantidad

        articulo.save()
        movimiento.delete()

        messages.success(request, "El movimiento ha sido eliminado correctamente.")
        return redirect("inventario:movimiento_list")

    return render(
        request,
        "movimiento/movimiento_delete.html",   # 👈 CORREGIDO
        {"movimiento": movimiento, "titulo": "Eliminar Movimiento de Inventario"}
    )
