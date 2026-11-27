from django.shortcuts import render, get_object_or_404, redirect
from inventario.models import Categoria, Producto, Cliente, Pedido, DetallePedido
from inventario.forms import CategoriaForm, ProductoForm


## Categorías

def listaCategorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categorias/listado_categorias.html',
                  {'categorias': categorias})


def registrarCategoria(request):
    if request.method == 'POST':
        formulario = CategoriaForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect('listado_categorias')
    else:
        formulario = CategoriaForm()

    return render(request, 'categorias/formulario_categoria.html',
                  {'formulario': formulario})


## Productos

def listaProductos(request):
    productos = Producto.objects.select_related('categoria').all()
    return render(request, 'productos/listado_productos.html',
                  {'productos': productos})


def detalleProducto(request, id):
    producto = get_object_or_404(
        Producto.objects.select_related('categoria'),
        id=id
    )
    return render(request, 'productos/detalle_producto.html',
                  {'producto': producto})


def registrarProducto(request):
    if request.method == 'POST':
        formulario = ProductoForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect('listado_productos')
    else:
        formulario = ProductoForm()

    return render(request, 'productos/formulario_producto.html',
                  {'formulario': formulario})


## Clientes

def listaClientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'clientes/listado_clientes.html',
                  {'clientes': clientes})


def detalleCliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    return render(request, 'clientes/detalle_cliente.html',
                  {'cliente': cliente})


## Pedidos

def listaPedidos(request):
    pedidos = Pedido.objects.select_related('cliente').all()
    return render(request, 'pedidos/listado_pedidos.html',
                  {'pedidos': pedidos})


def detallePedido(request, id):
    pedido = get_object_or_404(
        Pedido.objects.select_related('cliente'),
        id=id
    )
    detalles = DetallePedido.objects.select_related('producto').filter(pedido=pedido)
    return render(request, 'pedidos/detalle_pedido.html',
                  {'pedido': pedido, 'detalles': detalles})


## Detalles de Pedido

def listaDetallesPedido(request):
    detalles = DetallePedido.objects.select_related('pedido', 'pedido__cliente', 'producto').all()
    return render(request, 'detalles_pedido/listado_detalles.html',
                  {'detalles': detalles})


def detalleDetallePedido(request, id):
    detalle = get_object_or_404(
        DetallePedido.objects.select_related('pedido', 'pedido__cliente', 'producto'),
        id=id
    )
    return render(request, 'detalles_pedido/detalle_detalle.html',
                  {'detalle': detalle})