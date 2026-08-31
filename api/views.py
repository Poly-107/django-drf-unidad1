from django.shortcuts import render
from rest_framework import viewsets
from .serializer import ProgrammerSerializer
from .models import programmer

# Vista 1: Inicio
def index_view(request):
    return render(request, 'api/index.html')

# Vista 2: Servicios (Gestión de programadores enmascarada)
def servicios_view(request):
    return render(request, 'api/programmers.html')

# Vista 3: Contacto
def contacto_view(request):
    return render(request, 'api/contacto.html')

# Endpoint API DRF
class ProgrammerViewSet(viewsets.ModelViewSet):
    queryset = programmer.objects.all()
    serializer_class = ProgrammerSerializer