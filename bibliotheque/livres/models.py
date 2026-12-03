from datetime import date
from django.db import models


class Livre(models.Model):
    """Represents a book in the library."""

    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=100)
    date_publication = models.DateField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.titre} - {self.auteur}"


class Emprunt(models.Model):
    """Represents a book borrowing record."""

    livre = models.ForeignKey(Livre, on_delete=models.CASCADE)
    nom_emprunteur = models.CharField(max_length=100)
    date_emprunt = models.DateField(default=date.today)

    def __str__(self):
        return f"{self.nom_emprunteur} a emprunté {self.livre.titre}"
