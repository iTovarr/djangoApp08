from django.shortcuts import render, redirect
from django.db import transaction
from inventario.models import Producto, Lote
from .models import Venta, DetalleVenta

@transaction.atomic
def procesar_venta(request):
    if request.method == "POST":
        producto_id = request.POST.get('producto_id')
        cantidad_pedida = int(request.POST.get('cantidad'))
        
        producto = Producto.objects.get(id=producto_id)
        
        if producto.stock_total >= cantidad_pedida:
            # Crear la cabecera de la venta
            venta = Venta.objects.create(total=producto.precio * cantidad_pedida)
            
            # Descontar de lotes (El que vence primero sale primero)
            lotes = producto.lotes.filter(cantidad__gt=0).order_by('fecha_vencimiento')
            por_descontar = cantidad_pedida
            
            for lote in lotes:
                if por_descontar <= 0: break
                
                if lote.cantidad >= por_descontar:
                    lote.cantidad -= por_descontar
                    lote.save()
                    por_descontar = 0
                else:
                    por_descontar -= lote.cantidad
                    lote.cantidad = 0
                    lote.save()
            
            return redirect('vender')
    
    productos = Producto.objects.all()
    return render(request, 'ventas/pos.html', {'productos': productos})
