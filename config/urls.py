"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from inventario.views import (
    listaCategorias, registrarCategoria,
    listaProductos, detalleProducto, registrarProducto,
    listaClientes, detalleCliente,
    listaPedidos, detallePedido,
    listaDetallesPedido, detalleDetallePedido
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Inicio directo a Productos
    path('', listaProductos, name='inicio'),

    # Categorías
    path('categorias/', listaCategorias, name='listado_categorias'),
    path('categorias/registrar/', registrarCategoria, name='registrarCategoria'),

    # Productos
    path('productos/', listaProductos, name='listado_productos'),
    path('productos/detalle/<int:id>/', detalleProducto, name='detalleProducto'),
    path('productos/registrar/', registrarProducto, name='registrarProducto'),

    # Clientes
    path('clientes/', listaClientes, name='listado_clientes'),
    path('clientes/detalle/<int:id>/', detalleCliente, name='detalleCliente'),

    # Pedidos
    path('pedidos/', listaPedidos, name='listado_pedidos'),
    path('pedidos/detalle/<int:id>/', detallePedido, name='detallePedido'),

    # Detalles de Pedido
    path('detalles-pedido/', listaDetallesPedido, name='listado_detalles'),
    path('detalles-pedido/detalle/<int:id>/', detalleDetallePedido, name='detalleDetallePedido'),
]