from.serializers import ExpeditionSerializer
from rest_framework import viewsets
from .models import Expedition 


class ExpeditionViewSet(viewsets.ModelViewSet):
    queryset = Expedition.objects.all().order_by('-created_at')
    serializer_class = ExpeditionSerializer

    def perform_create(self, serializer):
        serializer.save(entreprise=self.request.user.entreprise)