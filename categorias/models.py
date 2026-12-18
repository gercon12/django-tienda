from django.db import models

# Create your models here.
class CategoriasModel(models.Model):
    # String(255) => CharField
    # Text        => TextField
    # Boolean     => BooleanField
    # DateTime    => DateTimeField
    #nombre, descripcion, activo, fecha_creacion

    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField()
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'categorias'