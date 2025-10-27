from django import forms
from .models import Venta # Importa Venta en lugar de Producto

class VentaForm(forms.ModelForm): # Cambia ProductoForm a VentaForm
    class Meta:
        model = Venta # Usa el modelo Venta
        # Ajusta los campos según los campos del modelo Venta
        fields = ['id_cliente', 'total_venta', 'metodo_pago', 'id_empleados', 'id_producto', 'cantidad', 'foto']
        # No incluimos 'id_venta' ni 'fecha_venta' porque son autogenerados.