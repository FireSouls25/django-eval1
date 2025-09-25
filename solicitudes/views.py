from django.shortcuts import render, redirect
from .forms import SolicitudForm

def nueva_solicitud(request):
    if request.method == 'POST':
        form = SolicitudForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('solicitud_exito')  # redirige a una página de éxito
    else:
        form = SolicitudForm()
    return render(request, 'solicitudes/nueva_solicitud.html', {'form': form})

def solicitud_exito(request):
    return render(request, 'solicitudes/exito.html')