from django import forms

from django.contrib.auth.forms import UserCreationForm
from .models import Clima, UsuarioPersonalizado


class ClimaForm(forms.ModelForm):
    class Meta:
        model = Clima
        fields = [
            "ciudad",
            "fecha_y_hora",
            "temperatura",
        ]
        widgets = {
            "ciudad": forms.Select(attrs={"class": "bg-white text-black"}),
            "fecha_y_hora": forms.DateTimeInput(attrs={"type": "datetime-local","class": "bg-white text-black"}),
            "temperatura": forms.NumberInput(attrs={"class": "bg-white text-black"})
        }

class UsuarioPersonalizadoForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UsuarioPersonalizado
        fields = UserCreationForm.Meta.fields