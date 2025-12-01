from django.shortcuts import render
from .form import ParticipanteForm, EventoForm
from .models import Evento, Participante

def index(request):
    eventos = Evento.objects.all()
    participantes = Participante.objects.all()
    return render(request, 'index.html', {'eventos': eventos, 'participantes': participantes})

def registro_exito(request):
    return render(request, 'registro_exito.html')

def base(request):
    return render(request, 'base.html')

def formulario_base(request):
    return render(request, 'formulario_base.html')

def registrar_participante(request):
    if request.method == 'POST':
        form = ParticipanteForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'registro_exito.html')
    else:
        form = ParticipanteForm()
    return render(request, 'registro_participante.html', {'form': form})

def registrar_evento(request):
    if request.method == 'POST':
        evento_form = EventoForm(request.POST)
        if evento_form.is_valid():
            evento_form.save()
            return render(request, 'registro_exito.html')
    else:
        evento_form = EventoForm()
    return render(request, 'registro_evento.html', {'form': evento_form})

'''''
def contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            # Procesar datos
            nombre = form.cleaned_data['nombre']
            correo = form.cleaned_data['correo']
            mensaje = form.cleaned_data['mensaje']
            # Realizar alguna acción con los datos, como enviar un correo
            return render(request, 'contacto_exito.html', {'nombre': nombre})
    else:
        form = ContactoForm()
    
    return render(request, 'contacto.html', {'form': form})

'''