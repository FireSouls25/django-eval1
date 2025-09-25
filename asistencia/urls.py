from django.urls import path
from . import views

urlpatterns = [
    path('nueva/', views.asistencia_create, name='asistencia_new'),
    path('success/', views.asistencia_success, name='asistencia_success'),
]
