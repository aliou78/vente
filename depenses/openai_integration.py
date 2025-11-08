"""
Intégration OpenAI pour des réponses naturelles
Optionnel - nécessite une clé API OpenAI
"""
import os
import openai
from django.conf import settings


class OpenAIIntegration:
    def __init__(self):
        # Configuration OpenAI
        self.api_key = getattr(settings, 'OPENAI_API_KEY', None)
        if self.api_key:
            openai.api_key = self.api_key
        else:
            print("⚠️ Clé API OpenAI non configurée. Utilisez le mode basique.")
    
    def enhance_response(self, raw_data, question):
        """
        Améliore la réponse brute avec OpenAI pour un ton plus naturel
        """
        if not self.api_key:
            return raw_data
        
        try:
            prompt = f"""
Tu es un assistant financier personnel pour l'application MonBudget. 
L'utilisateur a posé cette question : "{question}"

Voici les données brutes calculées :
{raw_data}

Reformule ces données de manière naturelle, amicale et utile. 
Utilise un ton conversationnel et ajoute des conseils pratiques si approprié.
Garde les informations importantes mais rends le tout plus humain.

Réponse (en français, max 200 mots) :
"""
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Tu es un assistant financier personnel amical et utile."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Erreur OpenAI: {e}")
            return raw_data
    
    def generate_insights(self, user_data):
        """
        Génère des insights personnalisés basés sur les données de l'utilisateur
        """
        if not self.api_key:
            return "💡 Activez OpenAI pour des insights personnalisés !"
        
        try:
            prompt = f"""
Analyse ces données financières d'un utilisateur et donne des conseils personnalisés :

{user_data}

Fournis des conseils pratiques, des suggestions d'économie, et des recommandations.
Soyez positif et constructif.

Conseils (en français, max 150 mots) :
"""
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Tu es un conseiller financier personnel expert."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.8
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Erreur OpenAI: {e}")
            return "💡 Analyse des données en cours..."




