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
    categoria = models.CharField(choices=CATEGORIAS)
    descripcion = models.TextField(default="")
    ubicacion = models.CharField(default="", max_length=70)
    fecha = models.DateField()
    hora = models.TimeField()
    puntuacion = models.IntegerField()

    def __str__(self):
        return self.id

class Usuarios(models.Model):
    GENERO = [
        ("Hombre", "Hombre"),
        ("Mujer", "Mujer"),
    ]
    id = models.IntegerField(primary_key=True)
    nombre = models.CharField(max_length=50)
    fecha_nacimiento = models.DateField(default="2000-01-01")
    genero = models.CharField(choices=GENERO, default="")
    password = models.CharField(max_length=8)

    def __str__(self):
        return self.id