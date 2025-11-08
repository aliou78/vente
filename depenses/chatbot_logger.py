"""
Système de logs pour l'assistant IA
Permet de monitorer l'utilisation et les performances
"""
import logging
import json
from datetime import datetime
from django.contrib.auth.models import User
from django.db import models


class ChatbotLog(models.Model):
    """Modèle pour stocker les logs du chatbot"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.TextField()
    response = models.TextField()
    response_time = models.FloatField()  # en secondes
    timestamp = models.DateTimeField(auto_now_add=True)
    success = models.BooleanField(default=True)
    error_message = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.user.username} - {self.timestamp}"


class ChatbotLogger:
    """Logger pour l'assistant IA"""
    
    def __init__(self, user):
        self.user = user
        self.logger = logging.getLogger('chatbot')
        
        # Configuration du logger
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(logging.INFO)
    
    def log_question(self, question, response, response_time, success=True, error_message=None):
        """Enregistre une interaction avec le chatbot"""
        try:
            # Enregistrer dans la base de données
            ChatbotLog.objects.create(
                user=self.user,
                question=question,
                response=response,
                response_time=response_time,
                success=success,
                error_message=error_message
            )
            
            # Log dans les fichiers
            self.logger.info(f"User: {self.user.username} | Question: {question[:50]}... | Response time: {response_time:.2f}s | Success: {success}")
            
        except Exception as e:
            self.logger.error(f"Erreur lors de l'enregistrement du log: {e}")
    
    def get_user_stats(self):
        """Récupère les statistiques d'utilisation de l'utilisateur"""
        logs = ChatbotLog.objects.filter(user=self.user)
        
        total_questions = logs.count()
        successful_questions = logs.filter(success=True).count()
        avg_response_time = logs.aggregate(avg_time=models.Avg('response_time'))['avg_time'] or 0
        
        # Questions les plus fréquentes
        from django.db.models import Count
        frequent_questions = logs.values('question').annotate(
            count=Count('question')
        ).order_by('-count')[:5]
        
        return {
            'total_questions': total_questions,
            'successful_questions': successful_questions,
            'success_rate': (successful_questions / total_questions * 100) if total_questions > 0 else 0,
            'avg_response_time': avg_response_time,
            'frequent_questions': list(frequent_questions)
        }
    
    def get_recent_questions(self, limit=10):
        """Récupère les questions récentes"""
        return ChatbotLog.objects.filter(user=self.user).order_by('-timestamp')[:limit]
    
    def cleanup_old_logs(self, days=30):
        """Nettoie les anciens logs"""
        from datetime import timedelta
        cutoff_date = datetime.now() - timedelta(days=days)
        
        deleted_count = ChatbotLog.objects.filter(
            user=self.user,
            timestamp__lt=cutoff_date
        ).delete()[0]
        
        self.logger.info(f"Supprimé {deleted_count} anciens logs pour {self.user.username}")
        return deleted_count




