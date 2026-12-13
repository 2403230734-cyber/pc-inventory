from django.db import models
from django.conf import settings
class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100)
    def __str__(self): return self.nombre
class Categoria(models.Model):
    nombre = models.CharField(max_length=80, unique=True)
    def __str__(self): return self.nombre
class Producto(models.Model):
    propietario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT)
    categorias = models.ManyToManyField(Categoria)
    class Meta:
        ordering = ['-id']
