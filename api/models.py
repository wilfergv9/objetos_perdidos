from django.db import models

class ObjetoPerdido(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50)
    descripcion = models.CharField(max_length=200)
    lugar = models.CharField(max_length=100)
    fecha = models.DateField()
    estado = models.CharField(
    max_length=20,
    choices=[
        ('perdido', 'Perdido'),
        ('encontrado', 'Encontrado'),
    ],
    default='perdido'
    )
    imagen = models.FileField(upload_to='objetos/')
    fecha_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre
