from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q # Importar Q para búsquedas más complejas
from .models import Venta, Cliente # Importar Venta y Cliente
from .forms import VentaForm # Importar VentaForm

# --- Vistas para VENTA ---

def listar_ventas(request):
    # Usamos select_related para traer el objeto Cliente asociado en una sola consulta
    ventas = Venta.objects.select_related('id_cliente').all().order_by('-fecha_venta') # Ordenar por fecha_venta descendente

    query = request.GET.get('q')
    if query:
        # Búsqueda que puede incluir el nombre/apellido del cliente, ID de venta, método de pago, etc.
        ventas = ventas.filter(
            Q(id_venta__icontains=query) |
            Q(metodo_pago__icontains=query) |
            Q(id_cliente__nombre__icontains=query) | # Búsqueda por nombre del cliente
            Q(id_cliente__apellido__icontains=query) # Búsqueda por apellido del cliente
        ).distinct() # Usar distinct para evitar duplicados si un cliente coincide con nombre y apellido

    return render(request, 'app_venta/listar_ventas.html', {'ventas': ventas, 'query': query})

def detalle_venta(request, venta_id):
    # Usamos select_related para traer el objeto Cliente asociado
    venta = get_object_or_404(Venta.objects.select_related('id_cliente'), id_venta=venta_id)
    return render(request, 'app_venta/detalle_venta.html', {'venta': venta})

def crear_venta(request):
    if request.method == 'POST':
        form = VentaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_venta:listar_ventas') # Redirige a la lista de ventas
    else:
        form = VentaForm()
    return render(request, 'app_venta/formulario_venta.html', {'form': form, 'titulo': 'Registrar Nueva Venta'}) # Cambiado el título

def editar_venta(request, venta_id):
    venta = get_object_or_404(Venta, id_venta=venta_id)
    if request.method == 'POST':
        form = VentaForm(request.POST, request.FILES, instance=venta)
        if form.is_valid():
            form.save()
            return redirect('app_venta:detalle_venta', venta_id=venta.id_venta) # Redirige al detalle de la venta
    else:
        form = VentaForm(instance=venta)
    return render(request, 'app_venta/formulario_venta.html', {'form': form, 'titulo': 'Editar Venta'}) # Cambiado el título

def borrar_venta(request, venta_id):
    venta = get_object_or_404(Venta, id_venta=venta_id)
    if request.method == 'POST':
        venta.delete()
        return redirect('app_venta:listar_ventas') # Redirige a la lista de ventas
    return render(request, 'app_venta/confirmar_borrar_venta.html', {'venta': venta}) # Cambiado el nombre de la plantilla y el contexto
