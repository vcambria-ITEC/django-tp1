from django.db import models
from django.contrib.auth.models import AbstractUser

class Pais(models.Model):
    nombre = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)
    bandera_code = models.CharField(max_length=5)

    def bandera_url(self):  # Hardcodeado a un CDN de banderas para facilidad
        return f"https://flagcdn.com/{self.bandera_code}.svg"

    def __str__(self):
        return self.nombre

class Provincia(models.Model):
    nombre = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)
    pais = models.ForeignKey(
        Pais,
        on_delete=models.CASCADE,
        related_name="pais",
        default=None,
        blank=False,
        null=False
    )

    def __str__(self):
        return self.nombre

class Ciudad(models.Model):
    nombre = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)
    provincia = models.ForeignKey(
        Provincia,
        on_delete=models.CASCADE,
        related_name="provincia",
        default=None,
        blank=False,
        null=False        
    )

    def __str__(self):
        return self.nombre


class Clima(models.Model):
    ciudad = models.ForeignKey(
        Ciudad,
        on_delete=models.CASCADE,
        related_name="ciudad",
        default=None,
        blank=False,
        null=False
    )
    fecha_y_hora = models.DateTimeField()
    temperatura = models.DecimalField(max_digits=5, decimal_places=2)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.ciudad.nombre} - {self.fecha_y_hora}"
    

class UsuarioPersonalizado(AbstractUser):
    foto_perfil = models.ImageField(
        upload_to='users_fp/',
        null=True,
        blank=True
    )
    ciudades_favoritas = models.ManyToManyField(
        Ciudad,
    )