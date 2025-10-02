from django.contrib import admin
from .models import Articulo, Estudiante, EstudianteAutorizador, Comentario

admin.site.register(Articulo)
admin.site.register(Estudiante)
admin.site.register(EstudianteAutorizador)
admin.site.register(Comentario)