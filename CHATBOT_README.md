# 🤖 Assistant IA MonBudget

## Vue d'ensemble

L'Assistant IA MonBudget est un chatbot intelligent intégré à votre application de gestion de budget. Il vous permet d'interagir naturellement avec vos données financières en posant des questions en langage naturel.

## 🚀 Fonctionnalités

### ✅ Fonctionnalités de base
- **Analyse des dépenses** : Questions sur les périodes (semaine, mois, jour)
- **Statistiques** : Moyennes, totaux, catégories principales
- **Interface intuitive** : Suggestions rapides et historique des conversations
- **Sécurité** : Accessible uniquement aux utilisateurs connectés

### 🎯 Questions supportées

#### 📅 **Périodes**
- "Combien ai-je dépensé cette semaine ?"
- "Donne-moi le résumé du mois d'octobre"
- "Quelles sont mes dépenses d'aujourd'hui ?"

#### 📊 **Analyses**
- "Quelle est ma plus grande catégorie de dépenses ?"
- "Quelle est ma dépense moyenne par jour ?"
- "Montre-moi mes dépenses récentes"

#### 💰 **Totaux**
- "Donne-moi le total de mes dépenses"
- "Combien ai-je dépensé au total ?"

#### 📋 **Résumés**
- "Fais-moi un bilan général"
- "Donne-moi un aperçu de mes finances"

## 🔧 Installation et configuration

### 1. Dépendances
```bash
pip install -r requirements.txt
```

### 2. Configuration OpenAI (optionnel)
Pour des réponses plus naturelles, créez un fichier `.env` :
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Accès
- URL : `/chatbot/`
- Navigation : Menu "Assistant IA"

## 🎨 Interface utilisateur

### Composants principaux
1. **Champ de saisie** : Tapez votre question naturellement
2. **Suggestions rapides** : Boutons pour questions courantes
3. **Zone de réponse** : Affichage des réponses de l'assistant
4. **Historique** : Conservation des 10 dernières conversations
5. **Guide d'utilisation** : Aide intégrée

### Design responsive
- Interface Bootstrap 5
- Compatible mobile et desktop
- Animations et feedback visuel

## 🔒 Sécurité

- **Authentification requise** : `@login_required`
- **Isolation des données** : Chaque utilisateur voit uniquement ses données
- **Validation des entrées** : Protection contre les injections
- **Clés API sécurisées** : Stockage dans variables d'environnement

## 🛠️ Architecture technique

### Structure des fichiers
```
monbudget/
├── depenses/
│   ├── chatbot.py              # Logique d'analyse
│   ├── openai_integration.py   # Intégration OpenAI
│   ├── views.py               # Vues Django
│   └── urls.py                # Routes
├── templates/depenses/
│   └── chatbot.html           # Interface utilisateur
└── static/js/                 # JavaScript
```

### Flux de données
1. **Question utilisateur** → Interface
2. **Traitement** → `chatbot.py`
3. **Analyse données** → Requêtes Django ORM
4. **Amélioration** → OpenAI (optionnel)
5. **Réponse** → Interface utilisateur

## 📊 Types d'analyses

### Analyses temporelles
- **Semaine** : Lundi à dimanche
- **Mois** : Du 1er au dernier jour du mois
- **Jour** : Dépenses du jour actuel

### Analyses catégorielles
- **Top catégories** : Classement par montant
- **Répartition** : Pourcentages par catégorie
- **Évolution** : Comparaisons temporelles

### Analyses statistiques
- **Moyennes** : Par dépense, par jour
- **Totaux** : Montants globaux
- **Tendances** : Évolutions dans le temps

## 🎯 Exemples d'utilisation

### Questions simples
```
"Combien ai-je dépensé cette semaine ?"
→ Réponse : Total + nombre de dépenses + catégorie principale

"Quelle est ma plus grande catégorie ?"
→ Réponse : Top catégories avec pourcentages

"Montre-moi mes dépenses récentes"
→ Réponse : Liste des 5 dernières dépenses
```

### Questions complexes
```
"Donne-moi un bilan du mois"
→ Réponse : Résumé complet avec statistiques

"Quelle est ma dépense moyenne par jour ?"
→ Réponse : Calcul basé sur la période d'activité
```

## 🔧 Personnalisation

### Ajout de nouvelles analyses
1. Modifiez `chatbot.py`
2. Ajoutez une nouvelle méthode `_get_xxx_analysis()`
3. Intégrez dans `process_question()`

### Amélioration des réponses
1. Modifiez `openai_integration.py`
2. Ajustez les prompts pour votre contexte
3. Personnalisez le ton et le style

## 🐛 Dépannage

### Problèmes courants
1. **Erreur OpenAI** : Vérifiez la clé API
2. **Pas de réponse** : Vérifiez les données utilisateur
3. **Interface cassée** : Vérifiez les fichiers statiques

### Logs de debug
```python
# Dans chatbot.py
print(f"DEBUG - Question: {question}")
print(f"DEBUG - Réponse: {response}")
```

## 🚀 Améliorations futures

### Fonctionnalités avancées
- [ ] **Réponses vocales** (Text-to-Speech)
- [ ] **Graphiques intégrés** (Chart.js)
- [ ] **Prédictions** (tendances futures)
- [ ] **Alertes intelligentes** (dépassements de budget)
- [ ] **Export de conversations** (PDF, email)

### Intégrations
- [ ] **API externes** (taux de change, inflation)
- [ ] **Notifications push** (rappels de dépenses)
- [ ] **Synchronisation** (multi-appareils)

## 📞 Support

Pour toute question ou problème :
1. Vérifiez les logs Django
2. Testez avec des questions simples
3. Vérifiez la configuration OpenAI
4. Consultez la documentation Django

---

**Développé avec ❤️ pour MonBudget**




