from django.contrib import admin
from .models import Venta, Cliente # Importa Venta y Cliente en lugar de Producto y Proveedor

admin.site.register(Venta)    # Registra el modelo Venta
admin.site.register(Cliente)  # Registra el modelo Cliente