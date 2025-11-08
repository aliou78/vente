#!/usr/bin/env python
import os
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'monbudget.settings')
django.setup()

from depenses.models import Depense, Categorie
from django.contrib.auth.models import User
from datetime import datetime, timedelta
from decimal import Decimal

# Créer quelques catégories
cat1, _ = Categorie.objects.get_or_create(nom='Transport')
cat2, _ = Categorie.objects.get_or_create(nom='Alimentation')
cat3, _ = Categorie.objects.get_or_create(nom='Loisirs')

# Récupérer l'utilisateur demo
user = User.objects.get(username='demo')

# Créer des dépenses pour cette semaine
today = datetime.now().date()
start_week = today - timedelta(days=today.weekday())
end_week = start_week + timedelta(days=6)

print(f"Semaine actuelle: {start_week} à {end_week}")

# Dépenses de cette semaine
for i in range(3):
    date = start_week + timedelta(days=i)
    Depense.objects.create(
        utilisateur=user,
        categorie=cat1,
        montant=Decimal('5000'),
        description=f'Essence {i+1}',
        date=date
    )
    print(f"Créé: Essence {i+1} le {date}")

# Dépenses de la semaine dernière
for i in range(2):
    date = start_week - timedelta(days=i+1)
    Depense.objects.create(
        utilisateur=user,
        categorie=cat2,
        montant=Decimal('3000'),
        description=f'Courses {i+1}',
        date=date
    )
    print(f"Créé: Courses {i+1} le {date}")

print('Dépenses de test créées avec succès!')




