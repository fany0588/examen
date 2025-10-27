from django.db import models

class Venta(models.Model):
    id_venta = models.AutoField(primary_key=True)
    fecha_venta = models.DateTimeField(auto_now_add=True)
    id_cliente = models.ForeignKey('Cliente', on_delete=models.SET_NULL, null=True, blank=True, related_name='ventas')
    total_venta = models.DecimalField(max_digits=10, decimal_places=2)
    metodo_pago = models.CharField(max_length=50)
    id_empleados = models.IntegerField(blank=True, null=True) # Se mantiene como IntegerField, pero ahora es opcional.
    id_producto = models.IntegerField(blank=True, null=True) # Se cambió a IntegerField y es opcional.
    cantidad = models.IntegerField()
    foto = models.ImageField(upload_to='img_ventas/', blank=True, null=True)

    def __str__(self):
        return f"Venta {self.id_venta} - {self.fecha_venta.strftime('%Y-%m-%d')}"

    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"
        ordering = ['-fecha_venta']

class Cliente(models.Model):
    id_cliente = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True, unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    # id_ventas ya está gestionado por la ForeignKey inversa en el modelo Venta a través de related_name='ventas'

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['apellido', 'nombre']

# El modelo Producto ya no es necesario aquí según las nuevas instrucciones,
# ya que id_producto en Venta ahora es un IntegerField simple y no una ForeignKey.
# Si en el futuro necesitas un modelo Producto independiente, puedes añadirlo de nuevo.