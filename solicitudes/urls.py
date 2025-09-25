from django.urls import path
from . import views

urlpatterns = [
    path('nueva/', views.nueva_solicitud, name='nueva_solicitud'),
    path('exito/', lambda request: render(request, 'solicitudes/exito.html'), name='solicitud_exito'),
]