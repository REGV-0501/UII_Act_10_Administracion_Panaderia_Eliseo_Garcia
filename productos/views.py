from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from .models import Producto  
from .forms import ProductoForm
from django.shortcuts import get_object_or_404, redirect

# Create your views here.
def index(request):
    return render(request, 'productos/index.html', {
        'productos': Producto.objects.all()
    })

def ver_productos(request, id):
    producto = Producto.objects.get(pk=id)
    return render(request, 'productos/ver_productos.html', {'producto': producto})

def add(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            nuevo_producto_nombre = form.cleaned_data['nombre']
            nuevo_producto_descripcion = form.cleaned_data['descripcion']
            nuevo_producto_precio_venta = form.cleaned_data['precio_venta']
            nuevo_producto_categoria = form.cleaned_data['categoria']
            nuevo_producto_stock_actual = form.cleaned_data['stock_actual']
            nuevo_producto_unidad_medida = form.cleaned_data['unidad_medida']
            nuevo_producto_imagen_url = form.cleaned_data['imagen_url']
        
            nuevo_producto = Producto(
                nombre=nuevo_producto_nombre,
                descripcion=nuevo_producto_descripcion,
                precio_venta=nuevo_producto_precio_venta,
                categoria=nuevo_producto_categoria,
                stock_actual=nuevo_producto_stock_actual,
                unidad_medida=nuevo_producto_unidad_medida,
                imagen_url=nuevo_producto_imagen_url
            )

            nuevo_producto.save()
            return render(request, 'productos/add.html', {
                'form': ProductoForm(),
                'success': True
            })

    else:
        # ✅ Aquí cargas el formulario cuando entras a la página
        form = ProductoForm()

    return render(request, 'productos/add.html', {'form': form})
def edit(request, id):
    producto = Producto.objects.get(pk=id)

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return render(request, 'productos/edit.html', {
                'form': form,
                'success': True
            })
    else:
        form = ProductoForm(instance=producto)

    return render(request, 'productos/edit.html', {
        'form': form,
        'success': False
    })
def delete_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    
    if request.method == "POST":
        producto.delete()
        return redirect('delete_success')  # Redirige a la página de éxito
    
    # Si es GET, mostramos la confirmación
    return render(request, 'productos/delete_confirm.html', {'producto': producto})

def delete_success(request):
    return render(request, 'productos/delete_success.html')