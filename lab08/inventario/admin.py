from django.contrib import admin
from .models import Producto

# inventario/admin.py
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    # Cambia 'stock' por 'stock_total'
    list_display = ('nombre', 'precio', 'stock_total')
