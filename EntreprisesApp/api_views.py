from.serializers import EntrepriseSerializer
from rest_framework import viewsets
from .models import Entreprise
from rest_framework.permissions import IsAuthenticated
from config.permissions import IsChargeur, IsOwnerEntrepriseOrAdmin


class EntrepriseViewSet(viewsets.ModelViewSet):
    queryset = Entreprise.objects.all().order_by('-created_at')
    serializer_class = EntrepriseSerializer
    owner_field = 'entreprise'

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated(), IsChargeur()]
        if self.action in ('update', 'partial_update', 'destroy'):
            return [IsAuthenticated(), IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]