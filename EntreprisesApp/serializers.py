from rest_framework import serializers
from .models import Entreprise
from django.utils import timezone

class EntrepriseSerializer( serializers.ModelSerializer ):
    class Meta():
        model=Entreprise
        fields='__all__'
        readonly = [ 'created_at','updated_at' ]

