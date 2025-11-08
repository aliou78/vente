#!/usr/bin/env python
"""
Script de test pour vérifier la validation stricte de l'Assistant IA
Teste que l'assistant rejette les questions non liées aux données financières
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'monbudget.settings')
django.setup()

from django.contrib.auth.models import User
from depenses.professional_chatbot import ProfessionalChatbot


def test_strict_validation():
    """Test de validation stricte - questions non financières"""
    
    print("🔒 Test de Validation Stricte - Assistant IA")
    print("=" * 60)
    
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
    
    # Questions NON liées aux données financières (doivent être rejetées)
    invalid_questions = [
        # Questions générales
        "Comment allez-vous ?",
        "Quel est votre nom ?",
        "Quelle heure est-il ?",
        "Quel temps fait-il ?",
        "Comment cuisiner un plat ?",
        "Où est la bibliothèque ?",
        
        # Questions techniques
        "Comment installer Python ?",
        "Qu'est-ce que Django ?",
        "Comment créer une base de données ?",
        "Quelle est la syntaxe SQL ?",
        
        # Questions personnelles
        "Quel est votre âge ?",
        "Où habitez-vous ?",
        "Quel est votre métier ?",
        "Avez-vous des enfants ?",
        
        # Questions aléatoires
        "Quelle est la capitale de la France ?",
        "Combien fait 2 + 2 ?",
        "Quelle est la couleur du ciel ?",
        "Comment fonctionne un ordinateur ?",
        
        # Questions vides ou incohérentes
        "asdfghjkl",
        "123456789",
        "???",
        "...",
        "",
    ]
    
    # Questions VALIDES liées aux données financières
    valid_questions = [
        "Combien ai-je dépensé cette semaine ?",
        "Quelle est ma plus grande catégorie de dépenses ?",
        "Donne-moi le résumé du mois d'octobre",
        "Quelles sont mes dépenses d'aujourd'hui ?",
        "Quelle est ma dépense moyenne par jour ?",
        "Montre-moi mes dépenses récentes",
        "Analyse complète des catégories",
        "Cherche les dépenses de transport",
        "Analyse des tendances",
        "aide",
    ]
    
    print(f"\n🚫 Test de {len(invalid_questions)} questions INVALIDES")
    print("-" * 60)
    
    invalid_success = 0
    invalid_errors = 0
    
    for i, question in enumerate(invalid_questions, 1):
        print(f"\n{i:2d}. Question INVALIDE : '{question}'")
        print("-" * 40)
        
        try:
            response = assistant.process_question(question)
            
            # Vérifier si la réponse contient le message d'erreur attendu
            if "Question non liée aux données financières" in response:
                print("✅ CORRECT : Question rejetée comme attendu")
                invalid_success += 1
            else:
                print("❌ ERREUR : Question acceptée alors qu'elle devrait être rejetée")
                print(f"📝 Réponse reçue : {response[:100]}...")
                invalid_errors += 1
                
        except Exception as e:
            print(f"❌ Exception : {str(e)}")
            invalid_errors += 1
    
    print(f"\n✅ Test de {len(valid_questions)} questions VALIDES")
    print("-" * 60)
    
    valid_success = 0
    valid_errors = 0
    
    for i, question in enumerate(valid_questions, 1):
        print(f"\n{i:2d}. Question VALIDE : '{question}'")
        print("-" * 40)
        
        try:
            response = assistant.process_question(question)
            
            # Vérifier si la réponse ne contient PAS le message d'erreur
            if "Question non liée aux données financières" not in response:
                print("✅ CORRECT : Question acceptée comme attendu")
                valid_success += 1
            else:
                print("❌ ERREUR : Question rejetée alors qu'elle devrait être acceptée")
                print(f"📝 Réponse reçue : {response[:100]}...")
                valid_errors += 1
                
        except Exception as e:
            print(f"❌ Exception : {str(e)}")
            valid_errors += 1
    
    # Résumé des tests
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ DES TESTS DE VALIDATION")
    print("=" * 60)
    
    print(f"\n🚫 QUESTIONS INVALIDES :")
    print(f"   ✅ Correctement rejetées : {invalid_success}")
    print(f"   ❌ Incorrectement acceptées : {invalid_errors}")
    print(f"   📈 Taux de réussite : {(invalid_success/(invalid_success+invalid_errors))*100:.1f}%")
    
    print(f"\n✅ QUESTIONS VALIDES :")
    print(f"   ✅ Correctement acceptées : {valid_success}")
    print(f"   ❌ Incorrectement rejetées : {valid_errors}")
    print(f"   📈 Taux de réussite : {(valid_success/(valid_success+valid_errors))*100:.1f}%")
    
    total_tests = invalid_success + invalid_errors + valid_success + valid_errors
    total_success = invalid_success + valid_success
    print(f"\n🎯 RÉSULTAT GLOBAL :")
    print(f"   📊 Total des tests : {total_tests}")
    print(f"   ✅ Succès totaux : {total_success}")
    print(f"   📈 Taux de réussite global : {(total_success/total_tests)*100:.1f}%")
    
    if invalid_errors == 0 and valid_errors == 0:
        print("\n🎉 TOUS LES TESTS SONT PASSÉS !")
        print("🔒 L'Assistant IA valide correctement les questions !")
        print("✅ Les questions non financières sont rejetées")
        print("✅ Les questions financières sont acceptées")
    else:
        print(f"\n⚠️ {invalid_errors + valid_errors} erreur(s) détectée(s)")
        print("🔧 Vérifiez la logique de validation")


def test_keyword_detection():
    """Test de détection des mots-clés financiers"""
    
    print("\n🔍 Test de Détection des Mots-Clés")
    print("=" * 50)
    
    try:
        user = User.objects.get(username='test_user')
    except User.DoesNotExist:
        print("❌ Utilisateur de test non trouvé")
        return
    
    assistant = ProfessionalChatbot(user)
    
    # Test des mots-clés financiers
    financial_keywords = [
        'dépense', 'dépenses', 'argent', 'montant', 'somme', 'total',
        'budget', 'financier', 'catégorie', 'transport', 'alimentation',
        'semaine', 'mois', 'jour', 'année', 'moyenne', 'statistique',
        'analyse', 'tendance', 'recherche', 'récent', 'plus', 'grand'
    ]
    
    print("🧠 Test de détection des mots-clés financiers :")
    
    for keyword in financial_keywords:
        intent = assistant._analyze_intent(keyword)
        if intent['type'] != 'invalid':
            print(f"✅ '{keyword}' → {intent['type']}")
        else:
            print(f"❌ '{keyword}' → invalid (problème de détection)")
    
    # Test des mots-clés non financiers
    non_financial_keywords = [
        'météo', 'cuisine', 'sport', 'musique', 'voyage', 'livre',
        'film', 'jeu', 'couleur', 'animal', 'plante', 'voiture'
    ]
    
    print("\n🚫 Test de détection des mots-clés non financiers :")
    
    for keyword in non_financial_keywords:
        intent = assistant._analyze_intent(keyword)
        if intent['type'] == 'invalid':
            print(f"✅ '{keyword}' → invalid (correctement rejeté)")
        else:
            print(f"❌ '{keyword}' → {intent['type']} (incorrectement accepté)")


if __name__ == "__main__":
    print("🔒 Démarrage des tests de validation stricte")
    print("=" * 60)
    
    try:
        # Test principal de validation
        test_strict_validation()
        
        # Test de détection des mots-clés
        test_keyword_detection()
        
        print("\n🎯 Tests de validation terminés !")
        
    except Exception as e:
        print(f"\n❌ Erreur lors des tests : {str(e)}")
        sys.exit(1)



