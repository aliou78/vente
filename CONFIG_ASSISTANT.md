# ⚙️ Configuration de l'Assistant IA Professionnel

## 🎯 **Paramètres de Configuration**

### **Limites et Contraintes**
```python
# Longueur maximale des questions
MAX_QUESTION_LENGTH = 500

# Nombre maximum de résultats de recherche
MAX_SEARCH_RESULTS = 5

# Nombre de dépenses récentes à afficher
MAX_RECENT_EXPENSES = 10

# Nombre de catégories dans le top
MAX_TOP_CATEGORIES = 5

# Période d'analyse des tendances (mois)
TREND_ANALYSIS_MONTHS = 6
```

### **Messages et Réponses**
```python
# Messages d'erreur personnalisés
ERROR_MESSAGES = {
    'no_data': "Aucune dépense enregistrée",
    'invalid_question': "Question non reconnue",
    'processing_error': "Erreur de traitement",
    'database_error': "Erreur de base de données"
}

# Messages de suggestion
SUGGESTION_MESSAGES = {
    'no_data': "Commencez par ajouter vos premières dépenses",
    'try_again': "Réessayez avec une question plus simple",
    'use_keywords': "Utilisez des mots-clés comme 'semaine', 'mois', 'catégorie'"
}
```

## 🔧 **Personnalisation**

### **Modifier les Réponses**
Pour personnaliser les réponses de l'assistant :

1. **Ouvrez** `depenses/professional_chatbot.py`
2. **Modifiez** les méthodes `_get_*_analysis()`
3. **Ajustez** les formats de réponse
4. **Testez** avec le script de test

### **Ajouter de Nouvelles Fonctionnalités**
Pour ajouter de nouvelles analyses :

1. **Créez** une nouvelle méthode `_get_new_analysis()`
2. **Ajoutez** la détection d'intention dans `_analyze_intent()`
3. **Implémentez** le gestionnaire dans `_handle_*()`
4. **Testez** la nouvelle fonctionnalité

### **Modifier les Mots-Clés**
Pour ajouter de nouveaux mots-clés :

```python
# Dans _analyze_intent()
if any(word in question for word in ['nouveau_mot', 'autre_mot']):
    intent['type'] = 'new_analysis_type'
```

## 📊 **Optimisations**

### **Performance**
- **Requêtes optimisées** avec select_related
- **Cache** des résultats fréquents
- **Pagination** pour les grandes listes
- **Indexation** des champs fréquemment utilisés

### **Mémoire**
- **Limitation** du nombre de résultats
- **Nettoyage** des objets temporaires
- **Gestion** des requêtes complexes

### **Base de Données**
- **Index** sur les champs de date et catégorie
- **Agrégations** optimisées
- **Requêtes** en lot pour les analyses

## 🎨 **Personnalisation de l'Interface**

### **Emojis et Formatage**
```python
# Emojis par type d'analyse
EMOJIS = {
    'week': '📅',
    'month': '📅',
    'day': '📅',
    'year': '📅',
    'category': '🏷️',
    'statistics': '📊',
    'trend': '📈',
    'budget': '💰',
    'search': '🔍',
    'help': '❓'
}

# Formatage des montants
def format_amount(amount):
    return f"{amount:,.0f} FCFA"
```

### **Couleurs et Styles**
```python
# Styles pour les réponses
STYLES = {
    'header': '**',
    'highlight': '**',
    'emphasis': '*',
    'separator': '---'
}
```

## 🔍 **Débogage**

### **Activer les Logs**
```python
import logging

# Configuration des logs
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Dans les méthodes
logger.debug(f"Question reçue: {question}")
logger.debug(f"Intention détectée: {intent}")
```

### **Tests de Débogage**
```python
# Test d'une question spécifique
def debug_question(question):
    assistant = ProfessionalChatbot(user)
    intent = assistant._analyze_intent(question)
    print(f"Question: {question}")
    print(f"Intention: {intent}")
    response = assistant.process_question(question)
    print(f"Réponse: {response}")
```

## 📈 **Métriques et Monitoring**

### **Métriques à Surveiller**
- **Temps de réponse** moyen
- **Taux de réussite** des questions
- **Types de questions** les plus fréquentes
- **Erreurs** les plus courantes

### **Logs de Performance**
```python
import time

def process_question_with_timing(self, question):
    start_time = time.time()
    response = self.process_question(question)
    end_time = time.time()
    
    logger.info(f"Question: {question[:50]}... - Temps: {end_time-start_time:.2f}s")
    return response
```

## 🚀 **Déploiement**

### **Variables d'Environnement**
```bash
# Configuration de production
DEBUG=False
DATABASE_URL=postgresql://user:pass@host:port/db
REDIS_URL=redis://localhost:6379/0

# Configuration de l'assistant
ASSISTANT_CACHE_TTL=3600
ASSISTANT_MAX_QUESTIONS_PER_MINUTE=60
```

### **Configuration de Production**
```python
# settings.py
ASSISTANT_CONFIG = {
    'cache_enabled': True,
    'cache_ttl': 3600,
    'max_questions_per_minute': 60,
    'enable_analytics': True,
    'log_level': 'INFO'
}
```

## 🔒 **Sécurité**

### **Validation des Entrées**
- **Sanitisation** des questions utilisateur
- **Limitation** de la longueur des questions
- **Validation** des paramètres de requête

### **Protection contre les Abus**
- **Rate limiting** par utilisateur
- **Validation** des permissions
- **Logs** de sécurité

---

**Configuration complète de l'Assistant IA Professionnel ! ⚙️**



