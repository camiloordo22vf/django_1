from django.db import models

class CoffeeRecord(models.Model):
    fecha = models.DateField()
    altitud = models.IntegerField()
    temperatura = models.DecimalField(max_digits=5, decimal_places=2)
    humedad = models.DecimalField(max_digits=5, decimal_places=2)
    precipitaciones = models.DecimalField(max_digits=7, decimal_places=2)
    variedad = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.fecha} - {self.variedad} - ${self.precio}"