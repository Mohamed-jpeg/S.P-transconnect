from django import forms
from .models import Entreprise , Utilisateur
from django.contrib.auth.forms import UserCreationForm

class EntrepriseForm(forms.ModelForm):
    class Meta:
        model = Entreprise
        fields = [
            "raison_sociale",
            "matricule_fiscal",
            "adresse",
            "type_entreprise",
            "gerant",
        ]

class UtulisateurForm(UserCreationForm):
    class Meta:
        model = Utilisateur
        fields=[
            'username',
            'email',
            'role',
        ]
