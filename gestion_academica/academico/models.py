from django.db import models

# ----------------------------------------
# 1. PROFESOR (Relación: 1 Profesor -> N Cursos)
# ----------------------------------------
class Profesor(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nombre


# ----------------------------------------
# 2. CURSO (ForeignKey con on_delete=models.CASCADE)
# ----------------------------------------
class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    profesor = models.ForeignKey(
        Profesor,
        on_delete=models.CASCADE,    # Borrado en cascada
        related_name="cursos"
    )

    def __str__(self):
        return self.nombre


# ----------------------------------------
# 3. ESTUDIANTE
# ----------------------------------------
class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    cursos = models.ManyToManyField(Curso, through="Inscripcion")

    def __str__(self):
        return self.nombre


# ----------------------------------------
# 4. INSCRIPCIÓN (Tabla intermedia ManyToMany)
# ----------------------------------------
class Inscripcion(models.Model):
    ESTADOS = [
        ("activo", "Activo"),
        ("finalizado", "Finalizado"),
    ]

    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)

    fecha_inscripcion = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="activo")
    nota_final = models.FloatField(null=True, blank=True)

    class Meta:
        unique_together = ("estudiante", "curso")  # Para evitar duplicados

    def __str__(self):
        return f"{self.estudiante} - {self.curso}"


# ----------------------------------------
# 5. PERFIL (OneToOneField)
# ----------------------------------------
class Perfil(models.Model):
    estudiante = models.OneToOneField(
        Estudiante,
        on_delete=models.CASCADE,
        related_name="perfil"
    )
    biografia = models.TextField(blank=True, null=True)
    foto_perfil = models.ImageField(upload_to="perfiles/", blank=True, null=True)
    redes_sociales = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.estudiante.nombre}"

