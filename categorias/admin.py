from django.contrib import admin
from .models import CategoriasModel

# Register your models here.
#admin.site.register(CategoriasModel)

@admin.register(CategoriasModel)
class CategoriasAdmin(admin.ModelAdmin):
    list_display = ["id", "nombre", "descripcion", "activo"]
    search_fields = ["nombre"]