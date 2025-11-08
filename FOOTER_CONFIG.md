# 🎨 Configuration du Footer Personnalisé

## 📝 Comment personnaliser vos informations

### 1. **Modification manuelle**

Éditez le fichier `templates/partials/footer.html` et remplacez :

```html
<!-- Remplacez ces valeurs par vos informations -->
<h6 class="mb-1">Votre Nom</h6>
<small class="text-muted">Développeur Full-Stack</small>

<!-- Vos liens sociaux -->
<a href="https://github.com/votre-username" target="_blank">
<a href="https://linkedin.com/in/votre-profile" target="_blank">
<a href="mailto:votre-email@example.com">
```

### 2. **Script automatique**

Exécutez le script de personnalisation :

```bash
python customize_footer.py
```

### 3. **Informations à personnaliser**

#### **Informations personnelles :**
- **Nom complet** : Votre nom et prénom
- **Titre professionnel** : Ex: "Développeur Full-Stack", "Ingénieur Logiciel"
- **Description** : Courte description de votre profil

#### **Liens sociaux :**
- **GitHub** : `https://github.com/votre-username`
- **LinkedIn** : `https://linkedin.com/in/votre-profile`
- **Email** : `votre-email@example.com`

### 4. **Exemple de personnalisation**

```html
<!-- Avant -->
<h6 class="mb-1">Votre Nom</h6>
<small class="text-muted">Développeur Full-Stack</small>

<!-- Après -->
<h6 class="mb-1">Jean Dupont</h6>
<small class="text-muted">Développeur Full-Stack & IA</small>
```

### 5. **Technologies affichées**

Le footer affiche automatiquement les technologies utilisées :
- Django
- Python
- Bootstrap
- JavaScript
- SQLite

### 6. **Responsive Design**

Le footer est entièrement responsive et s'adapte à tous les écrans :
- **Desktop** : 3 colonnes
- **Tablet** : 2 colonnes
- **Mobile** : 1 colonne

### 7. **Styles personnalisés**

Les styles CSS sont inclus dans `base.html` :
- Avatar circulaire avec gradient
- Liens sociaux avec animations
- Badges technologies colorés
- Design moderne et professionnel

## 🚀 Résultat

Après personnalisation, votre footer affichera :
- ✅ Votre nom et titre
- ✅ Vos liens GitHub et LinkedIn
- ✅ Votre email de contact
- ✅ Liens rapides vers l'application
- ✅ Technologies utilisées
- ✅ Design professionnel et moderne

## 📱 Responsive

Le footer s'adapte automatiquement :
- **Desktop** : Affichage en 3 colonnes
- **Tablet** : Affichage en 2 colonnes  
- **Mobile** : Affichage en 1 colonne

## 🎨 Personnalisation avancée

Pour des modifications plus poussées, éditez directement le fichier `templates/partials/footer.html` et les styles CSS dans `base.html`.




