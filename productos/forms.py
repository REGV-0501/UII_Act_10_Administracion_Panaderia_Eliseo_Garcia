from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio_venta', 'categoria', 'stock_actual', 'unidad_medida', 'imagen_url']
        labels = {
            'nombre':'Nombre',  
            'descripcion':'Descripción', 
            'precio_venta':'Precio', 
            'categoria':'Categoría', 
            'stock_actual':'Stock', 
            'unidad_medida':'Medida', 
            'imagen_url':'Imagen'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),  
            'descripcion':forms.TextInput(attrs={'class': 'form-control'}),
            'precio_venta':forms.NumberInput(attrs={'class': 'form-control'}), 
            'categoria':forms.NumberInput(attrs={'class': 'form-control'}),
            'stock_actual':forms.NumberInput(attrs={'class': 'form-control'}), 
            'unidad_medida':forms.TextInput(attrs={'class': 'form-control'}), 
            'imagen_url':forms.TextInput(attrs={'class': 'form-control'}),
        }