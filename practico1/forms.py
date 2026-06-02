from django import forms

from django.contrib.auth.forms import UserCreationForm
from .models import Clima, UsuarioPersonalizado

from django.contrib.auth import get_user_model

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

User = get_user_model()

class FotoPerfilForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['foto_perfil']
        widgets = {
            # Le damos un color claro al texto del input para que resalte
            'foto_perfil': forms.FileInput(attrs={
                'class': 'w-full text-sm text-stone-400 file:mr-4 file:py-2 file:px-4 file:rounded file:border-0 file:text-sm file:font-semibold file:bg-zinc-700 file:text-zinc-200 hover:file:bg-zinc-600 hover:cursor-pointer'
            }) 
        }
class UsuarioPersonalizadoForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UsuarioPersonalizado
        fields = UserCreationForm.Meta.fields
