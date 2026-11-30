#convertion from quesry sets to JSON
from rest_framework import serializers
from .models import Offre
from django.utils import timezone

class OffreSerializer( serializers.ModelSerializer ):
    class Meta():
        model = Offre
        fields = '__all__'
        readonly = [ 'created_at','updated_at' ]
    
   