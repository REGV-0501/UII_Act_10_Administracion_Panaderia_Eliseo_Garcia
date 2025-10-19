from django.db import models
    
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.IntegerField(default=0)
    stock_actual = models.IntegerField(default=0)
    unidad_medida = models.CharField(max_length=50, blank=True, null=True)
    imagen_url = models.URLField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.nombre
