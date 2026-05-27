from django.contrib import admin
from .models import Clima, Ciudad, Provincia, Pais

admin.site.register(Clima)

@admin.register(Ciudad)
class CiudadAdmin(admin.ModelAdmin):
    list_display = ("nombre", "provincia",)
    search_fields = ("nombre", "provincia__nombre",)
    list_filter = ("provincia__nombre",)

@admin.register(Provincia)
class ProvinciaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "pais",)
    search_fields = ("nombre", "pais__nombre",)
    list_filter = ("pais__nombre",)

@admin.register(Pais)
class PaisAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    search_fields = ("nombre",)
