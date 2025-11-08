# 🎨 Exemple de Personnalisation du Footer

## 📝 Remplacez ces valeurs par vos informations

### Dans le fichier `templates/partials/footer.html` :

```html
<!-- LIGNE 1 : Votre nom -->
<h6 class="mb-1">Votre Nom</h6>
<!-- REMPLACEZ PAR : -->
<h6 class="mb-1">Jean Dupont</h6>

<!-- LIGNE 2 : Votre titre -->
<small class="text-muted">Développeur Full-Stack</small>
<!-- REMPLACEZ PAR : -->
<small class="text-muted">Développeur Full-Stack & IA</small>

<!-- LIGNE 3 : Description -->
Passionné par le développement d'applications web modernes et l'intelligence artificielle.
<!-- REMPLACEZ PAR : -->
Spécialisé dans le développement d'applications web modernes avec Django et l'intelligence artificielle.

<!-- LIGNE 4 : GitHub -->
<a href="https://github.com/votre-username" target="_blank">
<!-- REMPLACEZ PAR : -->
<a href="https://github.com/jean-dupont" target="_blank">

<!-- LIGNE 5 : LinkedIn -->
<a href="https://linkedin.com/in/votre-profile" target="_blank">
<!-- REMPLACEZ PAR : -->
<a href="https://linkedin.com/in/jean-dupont-dev" target="_blank">

<!-- LIGNE 6 : Email -->
<a href="mailto:votre-email@example.com">
<!-- REMPLACEZ PAR : -->
<a href="mailto:jean.dupont@example.com">

<!-- LIGNE 7 : Copyright -->
<a href="https://github.com/votre-username" target="_blank" class="text-primary text-decoration-none">
    Votre Nom
</a>
<!-- REMPLACEZ PAR : -->
<a href="https://github.com/jean-dupont" target="_blank" class="text-primary text-decoration-none">
    Jean Dupont
</a>
```

## 🚀 Script de personnalisation automatique

Exécutez ce script pour personnaliser automatiquement :

```bash
python customize_footer.py
```

Le script vous demandera :
1. Votre nom complet
2. Votre titre professionnel
3. Votre description
4. Votre URL GitHub
5. Votre URL LinkedIn
6. Votre email

## 📱 Résultat final

Après personnalisation, votre footer affichera :

```
┌─────────────────────────────────────────────────────────┐
│  🧑‍💻 Développé par                                     │
│  [Avatar] Jean Dupont                                   │
│         Développeur Full-Stack & IA                     │
│                                                         │
│  🔗 Suivez-moi                                          │
│  [GitHub] [LinkedIn] [Email]                           │
│                                                         │
│  🛠️ Technologies                                        │
│  [Django] [Python] [Bootstrap] [JavaScript] [SQLite]   │
│                                                         │
│  © 2025 MonBudget - Développé avec ❤️ par Jean Dupont  │
└─────────────────────────────────────────────────────────┘
```

## 🎯 Avantages

- ✅ **Professionnel** : Design moderne et élégant
- ✅ **Responsive** : S'adapte à tous les écrans
- ✅ **Interactif** : Liens cliquables vers vos profils
- ✅ **Personnalisable** : Facile à modifier
- ✅ **SEO friendly** : Liens externes optimisés




