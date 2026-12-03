from django import forms
from .models import Livre, Emprunt


class LivreForm(forms.ModelForm):
    """Form for creating and updating a Livre."""

    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'date_publication', 'disponible']
        widgets = {
            'date_publication': forms.DateInput(attrs={'type': 'date'}),
        }


class EmpruntForm(forms.ModelForm):
    """Form for borrowing a Livre."""

    class Meta:
        model = Emprunt
        fields = ['nom_emprunteur']
