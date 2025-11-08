# 🌐 Guide HTTP pour le Développement Local - MonBudget

## ⚠️ **Problème Rencontré**

Vous recevez ce message d'erreur :
```
You're accessing the development server over HTTPS, but it only supports HTTP.
```

## 🔍 **Cause du Problème**

Le serveur de développement Django **ne supporte PAS HTTPS par défaut**. Il fonctionne uniquement avec **HTTP** pour le développement local.

### **Erreur Commune**
```
❌ https://127.0.0.1:8000  (Ne fonctionne PAS)
❌ https://localhost:8000   (Ne fonctionne PAS)
```

### **Solution Correcte**
```
✅ http://127.0.0.1:8000   (Fonctionne)
✅ http://localhost:8000    (Fonctionne)
```

## 🚀 **Comment Démarrer le Serveur**

### **1. Démarrer le Serveur**
```bash
cd monbudget
python manage.py runserver
```

### **2. Ouvrir dans le Navigateur**
```
✅ http://127.0.0.1:8000
```

### **3. URL Alternatives**
```
✅ http://localhost:8000
✅ http://127.0.0.1:8000/dashboard
✅ http://127.0.0.1:8000/chatbot
```

## 📝 **Corrections Apportées**

### **1. Désactivation de `sslserver`**
```python
INSTALLED_APPS = [
    # ...
    # 'sslserver',  # Commenté pour le développement local
]
```

### **2. Configuration HTTPS/HTTP**
```python
# En développement local (DEBUG=True)
SECURE_SSL_REDIRECT = False      # Pas de redirection HTTPS
SESSION_COOKIE_SECURE = False    # Cookies en HTTP
CSRF_COOKIE_SECURE = False       # Cookies CSRF en HTTP

# En production (DEBUG=False)
SECURE_SSL_REDIRECT = True       # Redirection HTTPS activée
SESSION_COOKIE_SECURE = True     # Cookies uniquement en HTTPS
CSRF_COOKIE_SECURE = True        # Cookies CSRF uniquement en HTTPS
```

## 🔧 **Vérification de la Configuration**

### **1. Vérifier DEBUG**
```python
# Dans settings.py
DEBUG = os.environ.get('DEBUG', 'True') == 'True'  # True en développement
```

### **2. Vérifier l'URL dans le Navigateur**
- ✅ **Barre d'adresse** : `http://127.0.0.1:8000` (avec **http://**)
- ❌ **Pas** : `https://127.0.0.1:8000` (avec **https://**)

### **3. Vérifier les Messages du Serveur**
```bash
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```
✅ Si vous voyez `http://127.0.0.1:8000/`, c'est correct !

## 🛠️ **Solutions aux Problèmes Courants**

### **Problème 1 : Le Navigateur Redirige Automatiquement vers HTTPS**
#### **Solution**
1. **Effacer le cache du navigateur**
   - Chrome/Edge : `Ctrl + Shift + Delete`
   - Firefox : `Ctrl + Shift + Delete`
   - Cocher "Cache" et "Cookies"

2. **Forcer HTTP manuellement**
   - Taper exactement : `http://127.0.0.1:8000`
   - Ne pas laisser le navigateur auto-compléter avec `https://`

3. **Mode Navigation Privée**
   - Ouvrir une fenêtre de navigation privée
   - Aller sur `http://127.0.0.1:8000`

### **Problème 2 : Extension de Navigateur Force HTTPS**
#### **Solution**
1. **Désactiver les extensions** (HTTPS Everywhere, etc.)
2. **Ou configurer** pour exclure `127.0.0.1` et `localhost`

### **Problème 3 : HSTS (HTTP Strict Transport Security)**
#### **Solution**
1. **Chrome** : Aller sur `chrome://net-internals/#hsts`
2. **Supprimer** `127.0.0.1` et `localhost` du domaine HSTS
3. **Redémarrer** le navigateur

## 📊 **Comparaison HTTP vs HTTPS**

### **Développement Local (HTTP)**
```
✅ http://127.0.0.1:8000
✅ Pas de certificat SSL requis
✅ Configuration simple
✅ Performances optimales
✅ Accès immédiat
```

### **Production (HTTPS)**
```
✅ https://votre-domaine.com
✅ Certificat SSL requis
✅ Sécurité renforcée
✅ Configuration plus complexe
✅ Recommandé pour production
```

## 🎯 **Rappel Important**

### **En Développement Local**
```
✅ Utilisez HTTP : http://127.0.0.1:8000
✅ DEBUG = True
✅ Pas de SSL/HTTPS nécessaire
✅ Serveur de développement Django standard
```

### **En Production**
```
✅ Utilisez HTTPS : https://votre-domaine.com
✅ DEBUG = False
✅ Certificat SSL requis
✅ Configuration HTTPS activée
```

## 🚀 **Commandes Utiles**

### **Démarrer le Serveur**
```bash
cd monbudget
python manage.py runserver
```

### **Démarrer sur un Port Spécifique**
```bash
python manage.py runserver 8080
# Accès : http://127.0.0.1:8080
```

### **Démarrer sur Toutes les Interfaces**
```bash
python manage.py runserver 0.0.0.0:8000
# Accès depuis d'autres appareils sur le réseau local
```

## ✅ **Vérification Finale**

### **Checklist**
- [ ] Serveur démarré avec `python manage.py runserver`
- [ ] URL utilisée : `http://127.0.0.1:8000` (avec **http://**)
- [ ] Pas d'erreur HTTPS dans le terminal
- [ ] Page d'accueil s'affiche correctement
- [ ] Connexion utilisateur fonctionne
- [ ] Toutes les pages accessibles

## 📚 **Références**

- [Documentation Django - Serveur de Développement](https://docs.djangoproject.com/en/stable/ref/django-admin/#runserver)
- [Django Security Settings](https://docs.djangoproject.com/en/stable/topics/security/)
- [HTTP vs HTTPS - Guide Complet](https://www.cloudflare.com/learning/ssl/why-is-http-not-secure/)

---

**🌐 Utilisez HTTP pour le développement local !**

Pour toute question, consultez la documentation Django ou contactez le développeur.


