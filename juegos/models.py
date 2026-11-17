from django.db import models

class Planes(models.Model):
    id = models.IntegerField(primary_key=True)
    nombre = models.CharField(max_length=250)
    descripcion = models.TextField(default="")
    ubicacion = models.CharField(default="", max_length=70)
    fecha = models.DateField()
    hora = models.TimeField()
    estrellas = models.IntegerField()

    def __str__(self):
        return self.id