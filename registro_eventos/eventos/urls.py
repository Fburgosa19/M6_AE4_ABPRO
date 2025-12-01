from django.urls import path
from . import views

urlpatterns = [
        path('', views.index, name='index'),
        path('registro_participante/', views.registrar_participante, name='registro_participante'),
        path('registro_evento/', views.registrar_evento, name='registro_evento'),
        path('registro_exito/', views.registro_exito, name='registro_exito'),
]