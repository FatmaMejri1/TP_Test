from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_livres, name='liste_livres'),
    path('livre/<int:id>/', views.detail_livre, name='detail_livre'),
    path('ajouter/', views.ajouter_livre, name='ajouter_livre'),
    path('livre/<int:id>/modifier/', views.update_livre, name='update_livre'),
    path('non-disponibles/', views.livres_non_disponibles, name='livres_non_disponibles'),
    path('livre/<int:id>/emprunter/', views.emprunter_livre, name='emprunter_livre'),
]
