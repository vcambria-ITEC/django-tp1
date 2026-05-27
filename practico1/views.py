from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .models import Clima, Ciudad
from .forms import ClimaForm, FotoPerfilForm

def bienvenida(request):
    return render(request, 'practico1/index.html')

def clima(request):
    climas = Clima.objects.filter(activo=True).order_by('-fecha_y_hora')
    context = {
        'climas': climas
    }
    return render(request, 'practico1/clima.html', context)

def crear_clima(request):
    if request.method == "POST":
        form = ClimaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("clima")
    else:
        form = ClimaForm()

    return render(request, "practico1/crear_clima.html", {"form": form})

def editar_clima(request, id):

    clima = get_object_or_404(Clima, id=id)

    if request.method == "POST":
        form = ClimaForm(request.POST, instance=clima)
        if form.is_valid():
            form.save()
            return redirect("clima")
    else:
        form = ClimaForm(instance=clima)

    return render(request, "practico1/editar_clima.html", {"form": form})

def eliminar_clima(request, id):

    clima = get_object_or_404(Clima, id=id)

    if request.method == "POST":
        clima.activo = False
        clima.save()

        return redirect("clima")

    return render(request, "practico1/borrar_clima.html", {"clima": clima})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('clima')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {"form":form})

@login_required 
def mi_perfil(request):
    if request.method == 'POST':
        # Pasamos request.FILES para la imagen y el instance para no crear un usuario nuevo
        form = FotoPerfilForm(request.POST, request.FILES, instance=request.user)
        
        if form.is_valid():
            form.save()
            return redirect('mi_perfil')
    else:
        # Formulario pre-cargado con el usuario actual
        form = FotoPerfilForm(instance=request.user)
        
    return render(request, 'perfil/mi_perfil.html', {'form': form})