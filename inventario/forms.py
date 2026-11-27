from django import forms
from inventario.models import Categoria, Producto, Cliente


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = [
            'nombre',
            'descripcion'
        ]


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = [
            'categoria',
            'codigo_sku',
            'nombre',
            'precio_unitario',
            'stock_actual',
            'activo'
        ]
