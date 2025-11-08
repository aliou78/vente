#!/usr/bin/env python
"""
Script pour créer des données de démonstration réalistes pour MonBudget
"""
import os
import django
from datetime import datetime, timedelta
from decimal import Decimal
import random

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'monbudget.settings')
django.setup()

from depenses.models import Depense, Categorie
from django.contrib.auth.models import User

def create_demo_data():
    print("🚀 Création des données de démonstration...")
    
    # Créer l'utilisateur demo s'il n'existe pas
    user, created = User.objects.get_or_create(
        username='demo',
        defaults={
            'email': 'demo@monbudget.com',
            'first_name': 'Utilisateur',
            'last_name': 'Démonstration',
            'is_active': True
        }
    )
    
    if created:
        user.set_password('demo123')
        user.save()
        print("✅ Utilisateur demo créé")
    else:
        print("ℹ️ Utilisateur demo existe déjà")
    
    # Supprimer les anciennes données
    Depense.objects.filter(utilisateur=user).delete()
    Categorie.objects.all().delete()
    print("🧹 Anciennes données supprimées")
    
    # Créer les catégories
    categories_data = [
        'Alimentation',
        'Transport', 
        'Logement',
        'Santé',
        'Loisirs',
        'Shopping',
        'Éducation',
        'Services',
        'Épargne',
        'Autres'
    ]
    
    categories = []
    for cat_name in categories_data:
        categorie = Categorie.objects.create(nom=cat_name)
        categories.append(categorie)
    
    print(f"✅ {len(categories)} catégories créées")
    
    # Créer des dépenses réalistes pour les 3 derniers mois
    today = datetime.now().date()
    start_date = today - timedelta(days=90)
    
    # Dépenses par catégorie avec montants réalistes en CFA
    depenses_data = {
        'Alimentation': [
            {'desc': 'Courses au supermarché', 'min': 15000, 'max': 45000},
            {'desc': 'Restaurant', 'min': 3000, 'max': 15000},
            {'desc': 'Marché local', 'min': 5000, 'max': 20000},
            {'desc': 'Petit-déjeuner', 'min': 1000, 'max': 5000},
            {'desc': 'Café', 'min': 500, 'max': 2000},
        ],
        'Transport': [
            {'desc': 'Essence', 'min': 10000, 'max': 30000},
            {'desc': 'Transport en commun', 'min': 500, 'max': 3000},
            {'desc': 'Taxi', 'min': 2000, 'max': 8000},
            {'desc': 'Parking', 'min': 1000, 'max': 5000},
            {'desc': 'Entretien véhicule', 'min': 15000, 'max': 50000},
        ],
        'Logement': [
            {'desc': 'Loyer', 'min': 50000, 'max': 150000},
            {'desc': 'Électricité', 'min': 8000, 'max': 25000},
            {'desc': 'Eau', 'min': 3000, 'max': 10000},
            {'desc': 'Internet', 'min': 10000, 'max': 20000},
            {'desc': 'Charges', 'min': 5000, 'max': 15000},
        ],
        'Santé': [
            {'desc': 'Médecin', 'min': 5000, 'max': 20000},
            {'desc': 'Pharmacie', 'min': 2000, 'max': 10000},
            {'desc': 'Dentiste', 'min': 10000, 'max': 50000},
            {'desc': 'Optique', 'min': 15000, 'max': 80000},
            {'desc': 'Analyses', 'min': 5000, 'max': 25000},
        ],
        'Loisirs': [
            {'desc': 'Cinéma', 'min': 2000, 'max': 5000},
            {'desc': 'Sport', 'min': 5000, 'max': 15000},
            {'desc': 'Musée', 'min': 1000, 'max': 3000},
            {'desc': 'Concert', 'min': 5000, 'max': 25000},
            {'desc': 'Voyage', 'min': 50000, 'max': 200000},
        ],
        'Shopping': [
            {'desc': 'Vêtements', 'min': 10000, 'max': 50000},
            {'desc': 'Électronique', 'min': 25000, 'max': 150000},
            {'desc': 'Livres', 'min': 2000, 'max': 10000},
            {'desc': 'Cadeaux', 'min': 5000, 'max': 30000},
            {'desc': 'Divers', 'min': 1000, 'max': 15000},
        ],
        'Éducation': [
            {'desc': 'Formation', 'min': 20000, 'max': 100000},
            {'desc': 'Livre scolaire', 'min': 3000, 'max': 15000},
            {'desc': 'Cours', 'min': 10000, 'max': 50000},
            {'desc': 'Matériel scolaire', 'min': 5000, 'max': 25000},
        ],
        'Services': [
            {'desc': 'Coiffeur', 'min': 3000, 'max': 10000},
            {'desc': 'Réparation', 'min': 5000, 'max': 30000},
            {'desc': 'Nettoyage', 'min': 10000, 'max': 25000},
            {'desc': 'Assurance', 'min': 15000, 'max': 50000},
        ],
        'Épargne': [
            {'desc': 'Épargne mensuelle', 'min': 20000, 'max': 100000},
            {'desc': 'Investissement', 'min': 50000, 'max': 200000},
        ],
        'Autres': [
            {'desc': 'Divers', 'min': 1000, 'max': 10000},
            {'desc': 'Urgence', 'min': 5000, 'max': 50000},
        ]
    }
    
    # Créer les dépenses
    total_depenses = 0
    current_date = start_date
    
    while current_date <= today:
        # 1-4 dépenses par jour
        num_depenses = random.randint(1, 4)
        
        for _ in range(num_depenses):
            # Choisir une catégorie aléatoire
            categorie = random.choice(categories)
            categorie_name = categorie.nom
            
            if categorie_name in depenses_data:
                depense_info = random.choice(depenses_data[categorie_name])
                montant = random.randint(depense_info['min'], depense_info['max'])
                
                Depense.objects.create(
                    utilisateur=user,
                    categorie=categorie,
                    montant=Decimal(str(montant)),
                    description=depense_info['desc'],
                    date=current_date
                )
                total_depenses += 1
        
        current_date += timedelta(days=1)
    
    print(f"✅ {total_depenses} dépenses créées")
    print("🎉 Données de démonstration créées avec succès!")
    print("\n📊 Résumé:")
    print(f"   - Utilisateur: demo / demo123")
    print(f"   - Catégories: {len(categories)}")
    print(f"   - Dépenses: {total_depenses}")
    print(f"   - Période: {start_date} à {today}")
    print("\n🌐 Accédez à l'application: http://127.0.0.1:8000")

if __name__ == '__main__':
    create_demo_data()




