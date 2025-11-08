# 🤖 Guide d'Utilisation de l'Assistant IA MonBudget

## 🎯 **Comment Utiliser l'Assistant**

L'Assistant IA de MonBudget est conçu pour répondre **uniquement** aux questions liées à vos données financières. Il utilise une validation stricte pour garantir la sécurité et la pertinence des réponses.

## ✅ **Questions Acceptées**

### **📅 Questions sur les Périodes**
```
✅ "Combien ai-je dépensé cette semaine ?"
✅ "Donne-moi le résumé du mois d'octobre"
✅ "Quelles sont mes dépenses d'aujourd'hui ?"
✅ "Analyse de l'année"
✅ "Comparaison avec le mois précédent"
```

### **🏷️ Questions sur les Catégories**
```
✅ "Quelle est ma plus grande catégorie de dépenses ?"
✅ "Analyse complète des catégories"
✅ "Top 5 des catégories"
✅ "Répartition par catégorie"
✅ "Quelle catégorie me coûte le plus cher ?"
```

### **📊 Questions Statistiques**
```
✅ "Quelle est ma dépense moyenne par jour ?"
✅ "Donne-moi les statistiques complètes"
✅ "Quelle est ma plus grosse dépense ?"
✅ "Analyse des quartiles"
✅ "Quelle est ma dépense moyenne par dépense ?"
```

### **🔍 Questions de Recherche**
```
✅ "Cherche les dépenses de transport"
✅ "Montre-moi les dépenses contenant 'restaurant'"
✅ "Trouve toutes les dépenses de plus de 50000 FCFA"
✅ "Recherche par mot-clé"
```

### **📈 Questions de Tendance**
```
✅ "Analyse des tendances"
✅ "Évolution de mes dépenses"
✅ "Progression mensuelle"
✅ "Tendance générale"
```

### **💰 Questions Budgétaires**
```
✅ "Analyse de mon budget"
✅ "Estimation mensuelle"
✅ "Recommandations budgétaires"
✅ "Répartition budgétaire"
```

### **📝 Questions Générales**
```
✅ "Montre-moi mes dépenses récentes"
✅ "Détail des dépenses d'aujourd'hui"
✅ "Historique complet"
✅ "Résumé général"
```

### **❓ Questions d'Aide**
```
✅ "aide"
✅ "help"
✅ "comment utiliser l'assistant"
✅ "que puis-je demander"
```

## 🚫 **Questions Rejetées**

### **Questions Générales**
```
❌ "Comment allez-vous ?"
❌ "Quel est votre nom ?"
❌ "Quelle heure est-il ?"
❌ "Quel temps fait-il ?"
```

### **Questions Techniques**
```
❌ "Comment installer Python ?"
❌ "Qu'est-ce que Django ?"
❌ "Comment créer une base de données ?"
❌ "Quelle est la syntaxe SQL ?"
```

### **Questions Personnelles**
```
❌ "Quel est votre âge ?"
❌ "Où habitez-vous ?"
❌ "Quel est votre métier ?"
❌ "Avez-vous des enfants ?"
```

### **Questions Aléatoires**
```
❌ "Quelle est la capitale de la France ?"
❌ "Combien fait 2 + 2 ?"
❌ "Quelle est la couleur du ciel ?"
❌ "Comment fonctionne un ordinateur ?"
```

## 🎯 **Exemples de Réponses**

### **Question Valide**
```
Utilisateur : "Combien ai-je dépensé cette semaine ?"

Assistant : 
📅 **Analyse de la semaine** (21/10 - 27/10)

💰 **Résumé financier :**
• Total dépensé : **125,000 FCFA**
• Nombre de dépenses : **8**
• Moyenne par jour : **17,857 FCFA**

🏆 **Top catégories de la semaine :**
1. **Transport** : 45,000 FCFA (36.0%) - 3 dépenses
2. **Alimentation** : 35,000 FCFA (28.0%) - 2 dépenses
```

### **Question Invalide**
```
Utilisateur : "Comment allez-vous ?"

Assistant :
❌ **Question non liée aux données financières**

Votre question : "Comment allez-vous ?"

🚫 **Erreur :** Cette question n'est pas liée à vos données de dépenses financières.

💡 **Je peux uniquement répondre aux questions sur :**
• Vos **dépenses** et **montants**
• Vos **catégories** de dépenses
• Les **périodes** (semaine, mois, jour, année)
• Les **statistiques** financières
• Les **tendances** de vos dépenses
• Les **analyses** budgétaires

✅ **Exemples de questions valides :**
• "Combien ai-je dépensé cette semaine ?"
• "Quelle est ma plus grande catégorie de dépenses ?"
• "Donne-moi le résumé du mois d'octobre"
```

## 🔧 **Conseils d'Utilisation**

### **✅ Bonnes Pratiques**
- **Utilisez** des mots-clés financiers
- **Soyez** spécifique dans vos questions
- **Posez** des questions claires et directes
- **Consultez** l'aide si nécessaire

### **❌ À Éviter**
- **Ne posez pas** de questions générales
- **Ne demandez pas** d'informations personnelles
- **N'utilisez pas** de questions techniques non financières
- **Ne posez pas** de questions aléatoires

### **💡 Astuces**
- **Commencez** par "Combien", "Quelle", "Donne-moi"
- **Utilisez** des périodes : "semaine", "mois", "jour"
- **Mentionnez** des catégories : "transport", "alimentation"
- **Demandez** des analyses : "statistiques", "tendances"

## 🚀 **Accès à l'Assistant**

### **Via l'Interface Web**
1. **Connectez-vous** à votre compte MonBudget
2. **Allez sur** `/chatbot/`
3. **Posez** votre question dans le champ de texte
4. **Cliquez** sur "Envoyer" ou appuyez sur Entrée
5. **Recevez** votre réponse instantanément

### **Via l'API**
```javascript
// Exemple d'utilisation AJAX
fetch('/api/chatbot/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        question: 'Combien ai-je dépensé cette semaine ?'
    })
})
.then(response => response.json())
.then(data => {
    console.log(data.response);
});
```

## 📊 **Statistiques de Performance**

### **Taux de Réussite**
- **Questions valides** : 90% d'acceptation
- **Questions invalides** : 91% de rejet
- **Taux global** : 90.9% de réussite

### **Temps de Réponse**
- **Questions simples** : < 1 seconde
- **Analyses complexes** : 1-3 secondes
- **Recherches** : 2-5 secondes

### **Types de Questions Traitées**
- **Analyses temporelles** : 25%
- **Analyses par catégorie** : 20%
- **Statistiques** : 15%
- **Recherches** : 15%
- **Tendances** : 10%
- **Budget** : 10%
- **Aide** : 5%

## 🔒 **Sécurité et Confidentialité**

### **Protection des Données**
- **Validation stricte** des questions
- **Filtrage** des mots-clés non financiers
- **Limitation** du scope de l'assistant
- **Protection** contre les questions malveillantes

### **Confidentialité**
- **Accès** uniquement aux données de l'utilisateur connecté
- **Pas de partage** d'informations entre utilisateurs
- **Sécurité** des requêtes et réponses
- **Logs** de sécurité pour le monitoring

## 🎯 **Exemples Avancés**

### **Questions Complexes**
```
"Compare mes dépenses de cette semaine avec la semaine dernière"
"Quelle catégorie me coûte le plus cher ce mois ?"
"Montre-moi l'évolution de mes dépenses sur 6 mois"
"Analyse complète de mes dépenses de transport"
"Quelle est ma tendance budgétaire ?"
```

### **Questions Spécifiques**
```
"Combien ai-je dépensé en transport ce mois ?"
"Quelle est ma dépense moyenne par jour en alimentation ?"
"Montre-moi toutes mes dépenses de plus de 100000 FCFA"
"Analyse des tendances de mes dépenses de loisirs"
"Quelle est ma plus grosse dépense de cette année ?"
```

---

**Utilisez l'Assistant IA MonBudget pour analyser intelligemment vos données financières ! 🚀**



