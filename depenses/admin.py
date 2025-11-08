from django.contrib import admin
from .models import Categorie, Depense


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom']
    search_fields = ['nom']


@admin.register(Depense)
class DepenseAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'categorie', 'montant', 'date', 'description']
    list_filter = ['categorie', 'date', 'utilisateur']
    search_fields = ['description', 'categorie__nom']
    date_hierarchy = 'date'
    ordering = ['-date']




