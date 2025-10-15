# --- START OF FILE app_empleados/urls.py ---

# En tu archivo urls.py de la app app_empleados
# --- START OF FILE app_empleados/urls.py ---

# En tu archivo urls.py de la app app_empleados
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index_empleados'), # Página principal, lista empleados
    path('agregar/', views.agregar_empleado, name='agregar_empleado'),
    path('editar/<int:id>/', views.editar_empleado, name='editar_empleado'),
    path('borrar/<int:id>/', views.borrar_empleado, name='borrar_empleado'),
]