from rest_framework import generics
from .models import Producto
from .serializers import ProductoSerializer
from rest_framework.permissions import IsAuthenticated

class ProductoListView(generics.ListCreateAPIView): # <--- Agregué "Create"
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated] # <--- Quité el #
