from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from depenses.models import Categorie, Depense
from datetime import datetime, timedelta
from decimal import Decimal
import random


class Command(BaseCommand):
    help = 'Initialise les données de test pour MonBudget'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            default='demo',
            help='Nom d\'utilisateur pour le compte de démonstration'
        )
        parser.add_argument(
            '--email',
            type=str,
            default='demo@monbudget.com',
            help='Email pour le compte de démonstration'
        )
        parser.add_argument(
            '--password',
            type=str,
            default='demo123',
            help='Mot de passe pour le compte de démonstration'
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Initialisation des données de test...'))
        
        # Créer l'utilisateur de démonstration
        username = options['username']
        email = options['email']
        password = options['password']
        
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                'email': email,
                'first_name': 'Utilisateur',
                'last_name': 'Démonstration',
                'is_active': True
            }
        )
        
        if created:
            user.set_password(password)
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Utilisateur "{username}" créé avec succès'))
        else:
            self.stdout.write(self.style.WARNING(f'Utilisateur "{username}" existe déjà'))
        
        # Créer les catégories par défaut
        categories_data = [
            'Alimentation',
            'Transport',
            'Logement',
            'Santé',
            'Loisirs',
            'Shopping',
            'Éducation',
            'Autres'
        ]
        
        categories = []
        for cat_name in categories_data:
            categorie, created = Categorie.objects.get_or_create(nom=cat_name)
            categories.append(categorie)
            if created:
                self.stdout.write(f'Catégorie "{cat_name}" créée')
        
        # Créer des dépenses de test
        if not Depense.objects.filter(utilisateur=user).exists():
            self.stdout.write('Création des dépenses de test...')
            
            # Dépenses pour les 30 derniers jours
            for i in range(30):
                date = datetime.now().date() - timedelta(days=i)
                
                # 1-3 dépenses par jour
                num_depenses = random.randint(1, 3)
                
                for j in range(num_depenses):
                    categorie = random.choice(categories)
                    # Montants en CFA (plus réalistes pour l'Afrique de l'Ouest)
                    montant = Decimal(str(round(random.uniform(500, 50000), 0)))
                    
                    descriptions = {
                        'Alimentation': ['Courses au supermarché', 'Restaurant', 'Café', 'Petit-déjeuner'],
                        'Transport': ['Essence', 'Ticket de bus', 'Taxi', 'Parking'],
                        'Logement': ['Loyer', 'Charges', 'Électricité', 'Internet'],
                        'Santé': ['Médecin', 'Pharmacie', 'Dentiste', 'Optique'],
                        'Loisirs': ['Cinéma', 'Sport', 'Musée', 'Concert'],
                        'Shopping': ['Vêtements', 'Électronique', 'Livres', 'Cadeaux'],
                        'Éducation': ['Formation', 'Livre', 'Cours', 'Matériel scolaire'],
                        'Autres': ['Divers', 'Urgence', 'Réparation', 'Service']
                    }
                    
                    description = random.choice(descriptions.get(categorie.nom, ['Dépense']))
                    
                    Depense.objects.create(
                        utilisateur=user,
                        categorie=categorie,
                        montant=montant,
                        description=description,
                        date=date
                    )
            
            self.stdout.write(self.style.SUCCESS('Dépenses de test créées avec succès'))
        else:
            self.stdout.write(self.style.WARNING('Des dépenses existent déjà pour cet utilisateur'))
        
        self.stdout.write(self.style.SUCCESS('Initialisation terminée !'))
        self.stdout.write(f'Connectez-vous avec : {username} / {password}')
