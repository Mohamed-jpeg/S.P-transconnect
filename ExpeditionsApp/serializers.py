#convertion from quesry sets to JSON
from rest_framework import serializers
from .models import Expedition
from django.utils import timezone

class ExpeditionSerializer( serializers.ModelSerializer ):
    class Meta():
        model = Expedition
        fields = '__all__'
        readonly = [ 'reference','created_at','updated_at' , 'entreprise' ]
    
    def validate_date_souhaitee():
        if value < timezone.now().date():
            raise serializers.ValidationError("La date souhaitee ne peut pas etre dans le passe")
        return value
