"""
Gestionnaire de cache pour l'assistant IA
Optimise les performances en mettant en cache les calculs coûteux
"""
from django.core.cache import cache
from django.contrib.auth.models import User
from datetime import datetime, timedelta
import hashlib
import json


class ChatbotCacheManager:
    def __init__(self, user):
        self.user = user
        self.cache_prefix = f"chatbot_{user.id}_"
        self.cache_timeout = 300  # 5 minutes
    
    def get_cache_key(self, question):
        """Génère une clé de cache basée sur la question"""
        # Normaliser la question
        normalized_question = question.lower().strip()
        
        # Créer un hash de la question
        question_hash = hashlib.md5(normalized_question.encode()).hexdigest()
        
        return f"{self.cache_prefix}{question_hash}"
    
    def get_cached_response(self, question):
        """Récupère une réponse mise en cache"""
        cache_key = self.get_cache_key(question)
        return cache.get(cache_key)
    
    def set_cached_response(self, question, response):
        """Met en cache une réponse"""
        cache_key = self.get_cache_key(question)
        cache.set(cache_key, response, self.cache_timeout)
    
    def invalidate_user_cache(self):
        """Invalide tout le cache de l'utilisateur"""
        # Cette méthode pourrait être améliorée avec un système de tags
        # Pour l'instant, on utilise une approche simple
        pass
    
    def get_user_stats_cache(self):
        """Cache les statistiques de base de l'utilisateur"""
        cache_key = f"{self.cache_prefix}user_stats"
        return cache.get(cache_key)
    
    def set_user_stats_cache(self, stats):
        """Met en cache les statistiques de base"""
        cache_key = f"{self.cache_prefix}user_stats"
        cache.set(cache_key, stats, 600)  # 10 minutes
    
    def get_category_analysis_cache(self):
        """Cache l'analyse des catégories"""
        cache_key = f"{self.cache_prefix}category_analysis"
        return cache.get(cache_key)
    
    def set_category_analysis_cache(self, analysis):
        """Met en cache l'analyse des catégories"""
        cache_key = f"{self.cache_prefix}category_analysis"
        cache.set(cache_key, analysis, 300)  # 5 minutes




