from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['nom']
    
    def __str__(self):
        return self.nom


class Depense(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='depenses')
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name='depenses')
    montant = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    description = models.TextField(blank=True)
    date = models.DateField()
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Dépense"
        verbose_name_plural = "Dépenses"
        ordering = ['-date', '-date_creation']
    
    def __str__(self):
        return f"{self.categorie.nom} - {self.montant}€ - {self.date}"




