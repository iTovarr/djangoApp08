from django.db import models
from django.utils import timezone

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    codigo_barras = models.CharField(max_length=50, unique=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    requiere_receta = models.BooleanField(default=False)
    stock = models.PositiveIntegerField(default=0)

    @property
    def stock_total(self):
        # Solo suma lotes que no han vencido
        return sum(l.cantidad for l in self.lotes.filter(fecha_vencimiento__gt=timezone.now()))

class Lote(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='lotes')
    numero_lote = models.CharField(max_length=50)
    fecha_vencimiento = models.DateField()
    cantidad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.producto.nombre} - Lote {self.numero_lote}"
