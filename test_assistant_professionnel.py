#!/usr/bin/env python
"""
Script de test pour l'Assistant IA Professionnel
Teste toutes les fonctionnalités de l'assistant
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'monbudget.settings')
django.setup()

from django.contrib.auth.models import User
from depenses.professional_chatbot import ProfessionalChatbot


def test_assistant():
    """Test complet de l'assistant professionnel"""
    
    print("🤖 Test de l'Assistant IA Professionnel")
    print("=" * 50)
    
    # Créer un utilisateur de test
    try:
        user = User.objects.get(username='test_user')
    except User.DoesNotExist:
        user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123'
        )
        print("✅ Utilisateur de test créé")
    
    # Créer l'instance de l'assistant
    assistant = ProfessionalChatbot(user)
    print("✅ Assistant créé")
    
    # Questions de test
    test_questions = [
        # Questions temporelles
        "Combien ai-je dépensé cette semaine ?",
        "Donne-moi le résumé du mois",
        "Quelles sont mes dépenses d'aujourd'hui ?",
        "Analyse de l'année",
        
        # Questions statistiques
        "Quelle est ma dépense moyenne par jour ?",
        "Donne-moi les statistiques complètes",
        "Quelle est ma plus grosse dépense ?",
        
        # Questions par catégorie
        "Quelle est ma plus grande catégorie de dépenses ?",
        "Analyse complète des catégories",
        "Top 5 des catégories",
        
        # Questions de recherche
        "Cherche les dépenses de transport",
        "Montre-moi les dépenses contenant 'restaurant'",
        
        # Questions de tendance
        "Analyse des tendances",
        "Évolution de mes dépenses",
        
        # Questions budgétaires
        "Analyse de mon budget",
        "Estimation mensuelle",
        
        # Questions générales
        "Montre-moi mes dépenses récentes",
        "Résumé général",
        
        # Questions d'aide
        "aide",
        "comment utiliser l'assistant",
        
        # Questions complexes
        "Compare mes dépenses de cette semaine avec la semaine dernière",
        "Quelle catégorie me coûte le plus cher ce mois ?",
        "Montre-moi l'évolution de mes dépenses sur 6 mois",
    ]
    
    print(f"\n📝 Test de {len(test_questions)} questions")
    print("-" * 50)
    
    success_count = 0
    error_count = 0
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i:2d}. Question : {question}")
        print("-" * 30)
        
        try:
            response = assistant.process_question(question)
            print("✅ Réponse générée avec succès")
            print(f"📊 Longueur de la réponse : {len(response)} caractères")
            
            # Afficher un aperçu de la réponse
            preview = response[:200] + "..." if len(response) > 200 else response
            print(f"📝 Aperçu : {preview}")
            
            success_count += 1
            
        except Exception as e:
            print(f"❌ Erreur : {str(e)}")
            error_count += 1
    
    # Résumé des tests
    print("\n" + "=" * 50)
    print("📊 RÉSUMÉ DES TESTS")
    print("=" * 50)
    print(f"✅ Succès : {success_count}")
    print(f"❌ Erreurs : {error_count}")
    print(f"📈 Taux de réussite : {(success_count/(success_count+error_count))*100:.1f}%")
    
    if error_count == 0:
        print("\n🎉 Tous les tests sont passés avec succès !")
        print("🚀 L'Assistant IA Professionnel est prêt à l'utilisation !")
    else:
        print(f"\n⚠️ {error_count} erreur(s) détectée(s)")
        print("🔧 Vérifiez les logs pour plus de détails")


def test_specific_features():
    """Test de fonctionnalités spécifiques"""
    
    print("\n🔬 Test de fonctionnalités spécifiques")
    print("=" * 50)
    
    try:
        user = User.objects.get(username='test_user')
    except User.DoesNotExist:
        print("❌ Utilisateur de test non trouvé")
        return
    
    assistant = ProfessionalChatbot(user)
    
    # Test de l'analyse des intentions
    print("\n🧠 Test de l'analyse des intentions")
    test_intents = [
        "semaine",
        "mois",
        "catégorie",
        "moyenne",
        "comparer",
        "chercher",
        "tendance",
        "budget",
        "aide"
    ]
    
    for intent_word in test_intents:
        intent = assistant._analyze_intent(intent_word)
        print(f"• '{intent_word}' → {intent['type']}")
    
    print("\n✅ Test des intentions terminé")


if __name__ == "__main__":
    print("🚀 Démarrage des tests de l'Assistant IA Professionnel")
    print("=" * 60)
    
    try:
        # Test principal
        test_assistant()
        
        # Test des fonctionnalités spécifiques
        test_specific_features()
        
        print("\n🎯 Tests terminés avec succès !")
        
    except Exception as e:
        print(f"\n❌ Erreur lors des tests : {str(e)}")
        sys.exit(1)



