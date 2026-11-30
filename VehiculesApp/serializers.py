#convertion from quesry sets to JSON
from rest_framework import serializers
from .models import Vehicule
from django.utils import timezone

class VehiculeSerializer( serializers.ModelSerializer ):
    class Meta():
        model = Vehicule
        fields = '__all__'
        readonly = [ 'created_at','updated_at' ]
    
   