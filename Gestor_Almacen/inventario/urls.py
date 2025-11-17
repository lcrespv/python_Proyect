from django.urls import path
from .views import listar_articulos, crear_articulo, editar_articulo, eliminar_articulo
from .views import listar_proveedores, crear_proveedor, editar_proveedor, eliminar_proveedor
from .views import listar_categorias, crear_categoria, editar_categoria, eliminar_categoria
from .views import register
from .views import (listar_movimientos,registrar_entrada,registrar_salida,eliminar_movimiento,)


# Definir el namespace para esta aplicación
app_name = 'inventario'

urlpatterns = [
    # ========== URLs de Artículos ==========
    # READ: Lista de artículos. Al ser path(''), y estar incluido en la raíz del proyecto,
    # esta será la página de inicio (/).
    path('', listar_articulos, name='articulo_list'),

    # CREATE: Formulario para nuevo artículo (Ruta: /articulo/nuevo/)
    path('articulo/nuevo/', crear_articulo, name='articulo_create'),

    # UPDATE: Formulario para editar un artículo específico (Ruta: /articulo/editar/<int:pk>/)
    path('articulo/editar/<int:pk>/', editar_articulo, name='articulo_update'),

    # DELETE: Confirmación para eliminar un artículo específico (Ruta: /articulo/eliminar/<int:pk>/)
    path('articulo/eliminar/<int:pk>/', eliminar_articulo, name='articulo_delete'),

    # ========== URLs de Proveedores ==========
    # READ: Lista de proveedores (Ruta: /proveedores/)
    path('proveedores/', listar_proveedores, name='proveedor_list'),

    # CREATE: Formulario para nuevo proveedor (Ruta: /proveedor/nuevo/)
    path('proveedor/nuevo/', crear_proveedor, name='proveedor_create'),
    
    # UPDATE: Formulario para editar un proveedor específico (Ruta: /proveedor/editar/<int:pk>/)
    path('proveedor/editar/<int:pk>/', editar_proveedor, name='proveedor_update'),

    # DELETE: Confirmación para eliminar un proveedor específico (Ruta: /proveedor/eliminar/<int:pk>/)
    path('proveedor/eliminar/<int:pk>/', eliminar_proveedor, name='proveedor_delete'),

 # URLs de Categorías
    # =======================
    path('categorias/', listar_categorias, name='categoria_list'),

    path('categoria/nueva/', crear_categoria, name='categoria_create'),

    path('categoria/editar/<int:pk>/', editar_categoria, name='categoria_edit'),

    path('categoria/eliminar/<int:pk>/', eliminar_categoria, name='categoria_delete'),

    #URLs de STOCK Y MOVIMIENTOS
path("movimientos/", listar_movimientos, name="movimiento_list"),
path("movimientos/eliminar/<int:pk>/", eliminar_movimiento, name="eliminar_movimiento"),
path("movimientos/entrada/", registrar_entrada, name="movimiento_entrada"),
path("movimientos/salida/", registrar_salida, name="movimiento_salida"),

]



