from django.contrib import admin
from .models import Livre, Emprunt


@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    """Admin configuration for Livre displaying title and author."""

    list_display = ('titre', 'auteur')


admin.site.register(Emprunt)
