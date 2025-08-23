# cursoss/models.py
from django.db import models

class Curso(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre del curso")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    precio = models.DecimalField ( max_digits=10, decimal_places=2 , verbose_name="Precio")
    duracion = models.PositiveIntegerField(help_text="Duración en horas")
    activo = models.BooleanField(default=True, verbose_name="¿Activo?")
   
    def __str__(self):
        return self.nombre
    class Meta:
       db_table ="cursos_curso"


