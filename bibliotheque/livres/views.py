from django.shortcuts import render, get_object_or_404, redirect
from .models import Livre
from .forms import LivreForm, EmpruntForm


def liste_livres(request):
    """Display all available books."""
    livres = Livre.objects.filter(disponible=True)
    return render(request, 'livres/liste_livres.html', {'livres': livres})


def detail_livre(request, id):
    """Display details for a specific book."""
    livre = get_object_or_404(Livre, id=id)
    return render(request, 'livres/detail_livre.html', {'livre': livre})


def ajouter_livre(request):
    """Add a new book via LivreForm."""
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_livres')
    else:
        form = LivreForm()
    return render(request, 'livres/ajouter_livre.html', {'form': form})


def update_livre(request, id):
    """Edit an existing book via LivreForm."""
    livre = get_object_or_404(Livre, id=id)
    if request.method == 'POST':
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            return redirect('detail_livre', id=livre.id)
    else:
        form = LivreForm(instance=livre)
    return render(request, 'livres/update_livre.html', {'form': form, 'livre': livre})


def livres_non_disponibles(request):
    """Display all currently borrowed (unavailable) books."""
    livres = Livre.objects.filter(disponible=False)
    return render(request, 'livres/livres_non_disponibles.html', {'livres': livres})


def emprunter_livre(request, id):
    """Borrow an available book and mark it unavailable."""
    livre = get_object_or_404(Livre, id=id)

    # A book that is already borrowed cannot be borrowed again.
    if not livre.disponible:
        return redirect('livres_non_disponibles')

    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            emprunt = form.save(commit=False)
            emprunt.livre = livre
            emprunt.save()
            livre.disponible = False
            livre.save()
            return redirect('liste_livres')
    else:
        form = EmpruntForm()
    return render(request, 'livres/emprunter_livre.html', {'form': form, 'livre': livre})
