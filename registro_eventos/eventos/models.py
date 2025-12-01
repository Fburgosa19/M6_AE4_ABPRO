from django.db import models

class Evento(models.Model):
    nombre = models.CharField(max_length=20, null=False)
    fecha = models.DateField(null=False)
    ubicacion = models.CharField(max_length=255, blank=True)
    def __str__(self):
        return f"{self.nombre} - {self.fecha}"

class Participante(models.Model):
    evento = models.ForeignKey(Evento, related_name='participantes',  on_delete=models.CASCADE)
    nombre = models.CharField(max_length=20)
    correo = models.EmailField()
    def __str__(self):
        return f"{self.nombre} - {self.correo}"