from django.test import TestCase
from .models import Livre


class LivreTestCase(TestCase):
    """Tests for listing, adding, and borrowing books."""

    def setUp(self):
        Livre.objects.create(
            titre="Django Unchained",
            auteur="Tarantino",
            date_publication="2012-01-01",
        )

    def test_liste_livres(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_ajouter_livre(self):
        self.client.post('/ajouter/', {
            'titre': 'Nouveau Livre',
            'auteur': 'Auteur',
            'date_publication': '2024-11-01',
            'disponible': True,
        })
        self.assertEqual(Livre.objects.count(), 2)

    def test_emprunter_livre(self):
        livre = Livre.objects.first()
        self.client.post(f'/livre/{livre.id}/emprunter/', {'nom_emprunteur': 'Ali'})
        livre.refresh_from_db()
        self.assertFalse(livre.disponible)

    def test_detail_et_modifier_livre(self):
        livre = Livre.objects.first()
        detail_response = self.client.get(f'/livre/{livre.id}/')
        self.assertEqual(detail_response.status_code, 200)

        edit_get = self.client.get(f'/livre/{livre.id}/modifier/')
        self.assertEqual(edit_get.status_code, 200)

        edit_post = self.client.post(f'/livre/{livre.id}/modifier/', {
            'titre': 'Django Unchained (Updated)',
            'auteur': 'Tarantino',
            'date_publication': '2012-01-01',
            'disponible': True,
        })
        self.assertEqual(edit_post.status_code, 302)
        livre.refresh_from_db()
        self.assertEqual(livre.titre, 'Django Unchained (Updated)')

    def test_livres_non_disponibles_et_double_emprunt(self):
        livre = Livre.objects.first()
        self.client.post(f'/livre/{livre.id}/emprunter/', {'nom_emprunteur': 'Ali'})

        unavailable_response = self.client.get('/non-disponibles/')
        self.assertEqual(unavailable_response.status_code, 200)
        self.assertContains(unavailable_response, livre.titre)

        second_borrow = self.client.get(f'/livre/{livre.id}/emprunter/')
        self.assertEqual(second_borrow.status_code, 302)
