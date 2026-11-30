from.serializers import VehiculeSerializer
from rest_framework import viewsets
from .models import Vehicule 


class VehiculeViewSet(viewsets.ModelViewSet):
    queryset = Vehicule.objects.all().order_by('-created_at')
    serializer_class = VehiculeSerializer
