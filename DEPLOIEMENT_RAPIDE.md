# 🚀 Déploiement Rapide sur Render.com

## Étapes Rapides (5 minutes)

### 1. Préparer votre code

✅ Les fichiers suivants ont déjà été créés:
- `Procfile` ✓
- `runtime.txt` ✓
- `requirements.txt` (mis à jour) ✓
- `settings.py` (configuré pour la production) ✓
- `.gitignore` ✓

### 2. Mettre le code sur GitHub

```bash
# Si vous n'avez pas encore fait:
git init
git add .
git commit -m "Prêt pour le déploiement"
git remote add origin https://github.com/VOTRE_USERNAME/monbudget.git
git push -u origin main
```

### 3. Créer un compte Render

1. Allez sur [render.com](https://render.com)
2. Cliquez sur "Get Started for Free"
3. Inscrivez-vous avec votre compte GitHub

### 4. Créer la base de données PostgreSQL

1. Dans le Dashboard → "New" → "PostgreSQL"
2. Nom: `monbudget-db`
3. Plan: **Free** (750 heures/mois)
4. Région: Choisissez la plus proche
5. Cliquez sur "Create Database"
6. **IMPORTANT:** Notez les identifiants de connexion (Database URL)

### 5. Créer le service Web

1. "New" → "Web Service"
2. Connectez votre repository GitHub
3. Sélectionnez votre repository `monbudget`
4. Configuration:
   - **Name:** `monbudget` (ou un nom disponible)
   - **Environment:** `Python 3`
   - **Region:** Même région que la base de données
   - **Branch:** `main` (ou `master`)
   - **Root Directory:** (laissez vide)
   - **Build Command:** 
     ```
     pip install -r requirements.txt && python manage.py collectstatic --noinput
     ```
   - **Start Command:**
     ```
     gunicorn monbudget.wsgi:application
     ```
   - **Plan:** **Free** (750 heures/mois)

### 6. Configurer les variables d'environnement

Dans la section "Environment Variables", ajoutez:

```
SECRET_KEY=<générez-une-clé-sécurisée>
DEBUG=False
ALLOWED_HOSTS=votre-app.onrender.com
DATABASE_URL=<copiez-la-de-la-base-de-données>
```

**Pour générer SECRET_KEY:**
```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 7. Déployer

1. Cliquez sur "Create Web Service"
2. Render va automatiquement:
   - Cloner votre code
   - Installer les dépendances
   - Exécuter `collectstatic`
   - Démarrer l'application

### 8. Migrer la base de données

Une fois déployé, dans le shell de Render (onglet "Shell"):

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 9. Votre application est en ligne! 🎉

Votre URL sera: `https://votre-app.onrender.com`

---

## 🔄 Mises à jour automatiques

À chaque `git push` sur votre repository GitHub, Render déploiera automatiquement la nouvelle version!

---

## 📝 Checklist finale

- [ ] Code sur GitHub
- [ ] Compte Render créé
- [ ] Base de données PostgreSQL créée
- [ ] Service Web créé
- [ ] Variables d'environnement configurées
- [ ] Migrations exécutées
- [ ] Superutilisateur créé
- [ ] Application accessible en ligne

---

## 🆘 Problèmes courants

### Erreur: "No module named 'dj_database_url'"
→ Ajoutez `dj-database-url==2.1.0` dans requirements.txt (déjà fait ✓)

### Erreur: "Static files not found"
→ Vérifiez que `collectstatic` est dans la commande de build

### Erreur: "Database connection failed"
→ Vérifiez que `DATABASE_URL` est correctement configuré

### L'application est lente au démarrage
→ Normal pour le plan gratuit, l'application "s'endort" après 15 min d'inactivité. Le premier chargement prend ~30 secondes.

---

**Félicitations! Votre application est maintenant en ligne! 🚀**





