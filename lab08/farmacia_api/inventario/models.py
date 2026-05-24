from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    stock = models.IntegerField()
    fecha_vencimiento = models.DateField()

    def save(self, *args, **kwargs):
        if self.stock < 0:
            raise ValueError("El stock no puede ser negativo")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre
