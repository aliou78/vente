# MonBudget - Suivi intelligent de mes dépenses quotidiennes

Une application web Django complète pour gérer et suivre vos dépenses quotidiennes avec des statistiques visuelles et un tableau de bord intuitif.

## 🚀 Fonctionnalités

### 🔐 Authentification
- Inscription et connexion utilisateur
- Gestion des sessions
- Interface sécurisée

### 💰 Gestion des dépenses
- Ajout, modification et suppression de dépenses
- Catégorisation des dépenses
- Description détaillée
- Date personnalisable

### 📊 Tableau de bord
- Statistiques du mois actuel
- Comparaison avec le mois précédent
- Graphiques interactifs (Chart.js)
- Dépenses récentes

### 🔍 Filtrage et recherche
- Filtrage par période (jour/semaine/mois)
- Filtrage par catégorie
- Pagination des résultats

### 📈 Statistiques avancées
- Graphique en secteurs des dépenses par catégorie
- Évolution des dépenses
- Export CSV

### 🎨 Interface utilisateur
- Design responsive avec Bootstrap 5
- Mode sombre
- Interface intuitive
- Messages de feedback

## 🛠️ Technologies utilisées

- **Backend**: Django 5.2.4
- **Frontend**: HTML5, CSS3, JavaScript
- **Base de données**: SQLite
- **Framework CSS**: Bootstrap 5
- **Graphiques**: Chart.js
- **Icônes**: Bootstrap Icons

## 📦 Installation

### Prérequis
- Python 3.8+
- pip

### Étapes d'installation

1. **Cloner le projet**
```bash
git clone <repository-url>
cd monbudget
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Configurer la base de données**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Créer un superutilisateur**
```bash
python manage.py createsuperuser
```

5. **Lancer le serveur de développement**
```bash
python manage.py runserver
```

6. **Accéder à l'application**
Ouvrez votre navigateur et allez sur `http://127.0.0.1:8000`

## 🗄️ Structure de la base de données

### Modèle Categorie
- `nom`: Nom de la catégorie (CharField)

### Modèle Depense
- `utilisateur`: Référence vers l'utilisateur (ForeignKey)
- `categorie`: Référence vers la catégorie (ForeignKey)
- `montant`: Montant de la dépense (DecimalField)
- `description`: Description optionnelle (TextField)
- `date`: Date de la dépense (DateField)
- `date_creation`: Date de création (DateTimeField)
- `date_modification`: Date de dernière modification (DateTimeField)

## 🎯 Utilisation

### Première utilisation
1. Créez un compte via l'interface d'inscription
2. Connectez-vous avec vos identifiants
3. Ajoutez vos premières catégories de dépenses
4. Commencez à enregistrer vos dépenses

### Gestion des dépenses
- **Ajouter**: Cliquez sur "Ajouter une dépense" et remplissez le formulaire
- **Modifier**: Cliquez sur l'icône crayon dans la liste des dépenses
- **Supprimer**: Cliquez sur l'icône poubelle et confirmez la suppression

### Tableau de bord
- Consultez vos statistiques mensuelles
- Visualisez la répartition de vos dépenses par catégorie
- Comparez avec le mois précédent

### Filtrage
- Utilisez les filtres pour voir les dépenses par période
- Filtrez par catégorie pour une vue plus précise

## 🎨 Personnalisation

### Mode sombre
Cliquez sur le bouton de basculement en bas à droite pour activer/désactiver le mode sombre.

### Raccourcis clavier
- `Ctrl + N`: Nouvelle dépense
- `Ctrl + S`: Sauvegarder (dans un formulaire)
- `Échap`: Fermer les modales

## 📊 Export des données

L'application permet d'exporter vos dépenses au format CSV pour une analyse externe.

## 🔧 Configuration avancée

### Variables d'environnement
Créez un fichier `.env` à la racine du projet :

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Base de données
Par défaut, l'application utilise SQLite. Pour utiliser PostgreSQL ou MySQL, modifiez les paramètres dans `settings.py`.

## 🚀 Déploiement

### Production
1. Modifiez `DEBUG = False` dans `settings.py`
2. Configurez une base de données de production
3. Collectez les fichiers statiques : `python manage.py collectstatic`
4. Configurez un serveur web (Nginx + Gunicorn)

## 🤝 Contribution

1. Fork le projet
2. Créez une branche pour votre fonctionnalité
3. Committez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## 📝 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🆘 Support

Pour toute question ou problème, ouvrez une issue sur GitHub.

---

**MonBudget** - Suivez intelligemment vos dépenses quotidiennes ! 💰📊




