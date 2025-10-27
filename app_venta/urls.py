from django.urls import path
from . import views

app_name = 'app_venta' # Cambiado de 'app_artista' a 'app_venta'

urlpatterns = [
    # Rutas para el modelo Venta
    path('', views.listar_ventas, name='listar_ventas'), # Cambiado de listar_artistas a listar_ventas
    path('venta/<int:venta_id>/', views.detalle_venta, name='detalle_venta'), # Cambiado de artista_id a venta_id y detalle_artista a detalle_venta
    path('crear_venta/', views.crear_venta, name='crear_venta'), # Cambiado de crear_artista a crear_venta
    path('editar_venta/<int:venta_id>/', views.editar_venta, name='editar_venta'), # Cambiado de artista_id a venta_id y editar_artista a editar_venta
    path('borrar_venta/<int:venta_id>/', views.borrar_venta, name='borrar_venta'), # Cambiado de artista_id a venta_id y borrar_artista a borrar_venta
]