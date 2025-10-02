from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Artículos
    path('articulos/', views.lista_articulos, name='lista_articulos'),
    path('articulos/<int:articulo_id>/', views.detalle_articulo, name='detalle_articulo'),
    path('articulos/<int:articulo_id>/editar/', views.editar_articulo, name='editar_articulo'),
    path('articulos/crear/', views.crear_articulo, name='crear_articulo'),
    path('articulos/revisar/', views.revisar_articulos, name='revisar_articulos'),

    # Estudiantes
    path('estudiantes/', views.lista_estudiantes, name='lista_estudiantes'),
    path('estudiantes/crear/', views.crear_estudiante, name='crear_estudiante'),

    # Autorizadores
    path('autorizadores/', views.lista_autorizadores, name='autorizadores'),

    # Login / Logout
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.custom_logout, name='logout'),

    # Acerca
    path('acerca/', views.acerca, name='acerca'),
]
