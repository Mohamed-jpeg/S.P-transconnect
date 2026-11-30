from.serializers import OffreSerializer
from rest_framework import viewsets
from .models import Offre 


class OffresViewSet(viewsets.ModelViewSet):
    queryset = Offre.objects.all().order_by('-created_at')
    serializer_class = OffreSerializer