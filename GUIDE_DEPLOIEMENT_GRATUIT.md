# 🚀 Guide de Déploiement Gratuit pour MonBudget

Ce guide vous présente plusieurs options **GRATUITES** pour déployer votre application Django MonBudget.

## 📋 Options de Déploiement Gratuit

### 1. 🌟 **Render.com** (Recommandé - Le plus simple)

✅ **Avantages:**
- Plan gratuit avec 750 heures/mois
- Déploiement automatique depuis GitHub
- Support PostgreSQL gratuit
- SSL/HTTPS gratuit
- Facile à configurer

#### Étapes de déploiement sur Render:

1. **Préparer le projet**

   Créez un fichier `Procfile` à la racine:
   ```
   web: gunicorn monbudget.wsgi:application
   ```

   Créez un fichier `runtime.txt`:
   ```
   python-3.10.0
   ```

   Ajoutez dans `requirements.txt`:
   ```
   gunicorn==21.2.0
   whitenoise==6.6.0
   ```

2. **Modifier settings.py pour la production**

   ```python
   import os
   from pathlib import Path
   
   BASE_DIR = Path(__file__).resolve().parent.parent
   
   # Sécurité - Utilisez des variables d'environnement
   SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-change-in-production')
   DEBUG = os.environ.get('DEBUG', 'False') == 'True'
   ALLOWED_HOSTS = ['votre-app.onrender.com', 'localhost']
   
   # Base de données PostgreSQL (gratuite sur Render)
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': os.environ.get('DB_NAME'),
           'USER': os.environ.get('DB_USER'),
           'PASSWORD': os.environ.get('DB_PASSWORD'),
           'HOST': os.environ.get('DB_HOST'),
           'PORT': os.environ.get('DB_PORT', '5432'),
       }
   }
   
   # Static files avec WhiteNoise
   STATIC_URL = '/static/'
   STATIC_ROOT = BASE_DIR / 'staticfiles'
   STATICFILES_DIRS = [BASE_DIR / 'static']
   
   STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
   
   MIDDLEWARE = [
       'django.middleware.security.SecurityMiddleware',
       'whitenoise.middleware.WhiteNoiseMiddleware',  # Ajoutez ceci
       # ... reste du middleware
   ]
   ```

3. **Créer un compte Render**
   - Allez sur [render.com](https://render.com)
   - Inscrivez-vous avec GitHub

4. **Créer une base de données PostgreSQL**
   - Dans Render Dashboard → "New" → "PostgreSQL"
   - Choisissez le plan gratuit
   - Notez les identifiants de connexion

5. **Créer un service Web**
   - "New" → "Web Service"
   - Connectez votre repository GitHub
   - Configuration:
     - **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput`
     - **Start Command:** `gunicorn monbudget.wsgi:application`
   - Variables d'environnement:
     ```
     SECRET_KEY=votre_secret_key_tres_securise
     DEBUG=False
     DB_NAME=valeur_de_votre_postgres
     DB_USER=valeur_de_votre_postgres
     DB_PASSWORD=valeur_de_votre_postgres
     DB_HOST=valeur_de_votre_postgres
     DB_PORT=5432
     ```

6. **Migrer la base de données**
   - Dans le shell de Render ou via SSH:
     ```
     python manage.py migrate
     python manage.py createsuperuser
     ```

---

### 2. 🚂 **Railway.app** (Alternative excellente)

✅ **Avantages:**
- $5 crédit gratuit/mois
- Déploiement très rapide
- Base de données PostgreSQL incluse
- Interface simple

#### Étapes:

1. **Préparer le projet** (même configuration que Render)

2. **Créer un compte**
   - Allez sur [railway.app](https://railway.app)
   - Connectez avec GitHub

3. **Créer un nouveau projet**
   - "New Project" → "Deploy from GitHub repo"
   - Sélectionnez votre repository

4. **Ajouter PostgreSQL**
   - Dans votre projet → "New" → "Database" → "PostgreSQL"
   - Railway configure automatiquement les variables

5. **Déployer**
   - Railway détecte automatiquement Django
   - Ajoutez les variables d'environnement nécessaires

---

### 3. ✈️ **Fly.io** (Pour les applications performantes)

✅ **Avantages:**
- Gratuit pour les petites applications
- Très performant
- Global deployment

#### Étapes:

1. **Installer Fly CLI**
   ```bash
   # Windows (PowerShell)
   iwr https://fly.io/install.ps1 -useb | iex
   ```

2. **Créer l'application**
   ```bash
   fly auth signup
   fly launch
   ```

3. **Configurer fly.toml**
   ```toml
   [app]
     name = "monbudget"
     primary_region = "cdg"
   
   [build]
   
   [http_service]
     internal_port = 8000
     force_https = true
   ```

---

### 4. 🐍 **PythonAnywhere** (Simple mais limité)

✅ **Avantages:**
- Gratuit avec limitations
- Facile pour débutants
- Pas besoin de Git (optionnel)

#### Étapes:

1. Créez un compte sur [pythonanywhere.com](https://www.pythonanywhere.com)

2. Téléversez votre code via l'interface web ou Git

3. Configurez votre application Web dans l'onglet "Web"

4. Utilisez SQLite (incluse) ou MySQL (gratuit)

---

## 🔧 Préparation du Projet pour la Production

### Fichiers nécessaires:

1. **Procfile** (pour Render/Railway):
   ```
   web: gunicorn monbudget.wsgi:application
   ```

2. **runtime.txt**:
   ```
   python-3.10.0
   ```

3. **requirements.txt** (ajoutez):
   ```
   gunicorn==21.2.0
   whitenoise==6.6.0
   psycopg2-binary==2.9.9  # Si vous utilisez PostgreSQL
   ```

4. **.gitignore** (assurez-vous qu'il inclut):
   ```
   *.pyc
   __pycache__/
   .env
   db.sqlite3
   /staticfiles/
   .DS_Store
   ```

### Modifications dans settings.py:

```python
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Sécurité
SECRET_KEY = os.environ.get('SECRET_KEY')
DEBUG = os.environ.get('DEBUG', 'False') == 'True'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '').split(',')

# Base de données
if os.environ.get('DB_ENGINE') == 'postgresql':
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.environ.get('DB_NAME'),
            'USER': os.environ.get('DB_USER'),
            'PASSWORD': os.environ.get('DB_PASSWORD'),
            'HOST': os.environ.get('DB_HOST'),
            'PORT': os.environ.get('DB_PORT', '5432'),
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

# WhiteNoise pour servir les fichiers statiques
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Middleware (ajoutez WhiteNoise)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Après SecurityMiddleware
    # ... reste du middleware
]

# Sécurité HTTPS
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
```

---

## 📝 Checklist de Déploiement

- [ ] Projet mis sur GitHub (ou autre Git)
- [ ] Fichier `Procfile` créé
- [ ] `requirements.txt` mis à jour avec gunicorn et whitenoise
- [ ] `settings.py` configuré pour la production
- [ ] Variables d'environnement configurées
- [ ] `ALLOWED_HOSTS` configuré
- [ ] `DEBUG = False` en production
- [ ] Fichiers statiques collectés (`collectstatic`)
- [ ] Migrations exécutées
- [ ] Superutilisateur créé
- [ ] Test de l'application en production

---

## 🎯 Recommandation

**Pour débuter, je recommande Render.com** car:
- Interface très intuitive
- Configuration automatique
- Documentation excellente
- Support gratuit PostgreSQL
- Déploiement continu depuis GitHub

---

## 🔗 Ressources Utiles

- [Documentation Render](https://render.com/docs)
- [Documentation Railway](https://docs.railway.app)
- [Documentation Fly.io](https://fly.io/docs)
- [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)

---

**Bon déploiement! 🚀**


