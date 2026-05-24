from django.contrib import admin
from django.urls import path
# Cambiamos 'pagina_punto_venta' por 'procesar_venta'
from ventas.views import procesar_venta 

urlpatterns = [
    path('admin/', admin.site.urls),
    # Cambiamos aquí también el nombre de la función
    path('vender/', procesar_venta, name='vender'), 
]
