from django import forms
from .models import Estudiante, Articulo, Comentario

class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = ['titulo', 'contenido', 'autor']


class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'correo', 'carrera']


class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['estudiante', 'texto']
