from django import forms
from .models import Evento, Participante
from django.utils import timezone

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        labels = {
            'nombre': 'Nombre del Evento',
            'fecha': 'Fecha del Evento',
            'ubicacion': 'Ubicación del Evento',
        }
        fields = ['nombre', 'fecha', 'ubicacion']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_fecha(self):
        fecha = self.cleaned_data.get('fecha')
        if fecha < timezone.now().date():
            raise forms.ValidationError("La fecha no puede ser en el pasado.")
        return fecha

class ParticipanteForm(forms.ModelForm):
    class Meta:
        model = Participante
        fields = ['evento', 'nombre', 'correo']
        evento = forms.ModelChoiceField(queryset=Evento.objects.all(), empty_label="Seleccione un evento")
        labels = {
            'evento': 'Evento',
            'nombre': 'Nombre del Participante',
            'correo': 'Correo Electrónico',
        }
    def clean_correo(self):
        correo = self.cleaned_data.get('correo')
        if Participante.objects.filter(correo=correo).exists():
            raise forms.ValidationError("Este correo ya está registrado.")
        return correo