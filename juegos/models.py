from django.db import models

class Planes(models.Model):
    CATEGORIAS = [
        ("Cultura", "Cultura"),
        ("Deporte", "Deporte"),
        ("Gastronomía", "Gastronomía"),
        ("Música", "Música"),
        ("Juegos", "Juegos"),
    ]
    id = models.IntegerField(primary_key=True)
    nombre = models.CharField(max_length=250)
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, default="Sin categoría")
    descripcion = models.TextField(default="")
    ubicacion = models.CharField(default="", max_length=70)
    fecha = models.DateField()
    hora = models.TimeField()
    puntuacion = models.IntegerField()

    def __str__(self):
        return self.id

class Usuarios(models.Model):
    id = models.IntegerField(primary_key=True)
    nombre = models.CharField(max_length=50)
    password = models.CharField(max_length=8)

    def __str__(self):
        return self.id