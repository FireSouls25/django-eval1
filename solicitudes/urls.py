from django.urls import path
from django.shortcuts import render
from . import views

urlpatterns = [
    path('nueva/', views.nueva_solicitud, name='nueva_solicitud'),
    path('exito/', views.solicitud_exito, name='solicitud_exito'),
]