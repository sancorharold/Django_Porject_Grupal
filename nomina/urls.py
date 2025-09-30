from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Página principal
    path('empleados/', views.empleados_list, name='empleados_list'),
    path('nominas/', views.nominas_list, name='nominas_list'),
    path('estadisticas/', views.estadisticas, name='estadisticas'),
    path('empleados/nuevo/', views.empleado_create, name='empleado_create'),
    path('empleados/<int:pk>/editar/', views.empleado_edit, name='empleado_edit'),
    path('empleados/<int:pk>/eliminar/', views.empleado_delete, name='empleado_delete'),
]
