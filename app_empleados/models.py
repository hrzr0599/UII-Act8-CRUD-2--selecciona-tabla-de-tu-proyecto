from django.db import models

class Empleado(models.Model):
    id = models.AutoField(primary_key=True)  # ID auto-generado
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    puesto = models.CharField(max_length=100)
    salario = models.DecimalField(max_digits=10, decimal_places=2) # Salario con decimales
    fecha_contratacion = models.DateTimeField(auto_now_add=True) # Se establece automáticamente en la creación

    def __str__(self):
        return f'Empleado: {self.id} {self.nombre} {self.apellido} - {self.puesto}'