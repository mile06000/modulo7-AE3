from django.contrib import admin
from .models import Profesor, Curso, Estudiante, Inscripcion, Perfil

admin.site.register(Profesor)
admin.site.register(Curso)
admin.site.register(Estudiante)
admin.site.register(Inscripcion)
admin.site.register(Perfil)
