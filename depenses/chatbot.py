"""
Assistant intelligent pour MonBudget
Analyse les données de dépenses et répond aux questions de l'utilisateur
"""
import re
from datetime import datetime, timedelta, date
from decimal import Decimal
from django.db.models import Sum, Avg, Count, Q
from django.contrib.auth.models import User
from .models import Depense, Categorie

# Import optionnel d'OpenAI
try:
    from .openai_integration import OpenAIIntegration
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# Import du gestionnaire de cache
from .cache_manager import ChatbotCacheManager
from .chatbot_logger import ChatbotLogger


class MonBudgetAssistant:
    def __init__(self, user):
        self.user = user
        self.depenses = Depense.objects.filter(utilisateur=user)
        
        # Initialiser OpenAI si disponible
        if OPENAI_AVAILABLE:
            self.openai = OpenAIIntegration()
        else:
            self.openai = None
        
        # Initialiser le gestionnaire de cache (optionnel)
        try:
            self.cache_manager = ChatbotCacheManager(user)
        except:
            self.cache_manager = None
        
        # Initialiser le logger (optionnel)
        try:
            self.logger = ChatbotLogger(user)
        except:
            self.logger = None
    
    def process_question(self, question):
        """
        Traite la question de l'utilisateur et retourne une réponse
        """
        import time
        start_time = time.time()
        
        try:
            # Vérifier le cache d'abord (si disponible)
            if self.cache_manager:
                cached_response = self.cache_manager.get_cached_response(question)
                if cached_response:
                    response_time = time.time() - start_time
                    if self.logger:
                        self.logger.log_question(question, cached_response, response_time, success=True)
                    return cached_response
            
            question_lower = question.lower()
            
            # Détection des mots-clés et traitement
            if any(word in question_lower for word in ['semaine', 'cette semaine', 'semaine actuelle']):
                raw_response = self._get_weekly_summary()
            elif any(word in question_lower for word in ['mois', 'ce mois', 'mois actuel', 'octobre', 'novembre', 'décembre']):
                raw_response = self._get_monthly_summary()
            elif any(word in question_lower for word in ['aujourd\'hui', 'aujourd hui', 'ce jour']):
                raw_response = self._get_daily_summary()
            elif any(word in question_lower for word in ['catégorie', 'catégories', 'plus grande', 'principale']):
                raw_response = self._get_category_analysis()
            elif any(word in question_lower for word in ['moyenne', 'moyen', 'moyen par jour']):
                raw_response = self._get_average_analysis()
            elif any(word in question_lower for word in ['total', 'somme', 'combien', 'montant total']):
                raw_response = self._get_total_analysis()
            elif any(word in question_lower for word in ['résumé', 'bilan', 'aperçu', 'synthèse']):
                raw_response = self._get_general_summary()
            elif any(word in question_lower for word in ['dernière', 'récente', 'récentes']):
                raw_response = self._get_recent_expenses()
            elif any(word in question_lower for word in ['budget', 'analyse budget', 'recommandations']):
                raw_response = self._get_budget_analysis()
            elif any(word in question_lower for word in ['pattern', 'habitude', 'tendance', 'comportement']):
                raw_response = self._get_spending_patterns()
            elif any(word in question_lower for word in ['insight', 'conseil', 'recommandation', 'suggestion']):
                raw_response = self._get_financial_insights()
            else:
                raw_response = self._get_help_message()
            
            # Améliorer la réponse avec OpenAI si disponible
            if self.openai and raw_response != self._get_help_message():
                try:
                    enhanced_response = self.openai.enhance_response(raw_response, question)
                    # Mettre en cache la réponse améliorée (si disponible)
                    if self.cache_manager:
                        self.cache_manager.set_cached_response(question, enhanced_response)
                    response_time = time.time() - start_time
                    if self.logger:
                        self.logger.log_question(question, enhanced_response, response_time, success=True)
                    return enhanced_response
                except Exception as e:
                    print(f"Erreur OpenAI: {e}")
                    # Mettre en cache la réponse brute (si disponible)
                    if self.cache_manager:
                        self.cache_manager.set_cached_response(question, raw_response)
                    response_time = time.time() - start_time
                    if self.logger:
                        self.logger.log_question(question, raw_response, response_time, success=True)
                    return raw_response
            
            # Mettre en cache la réponse (si disponible)
            if self.cache_manager:
                self.cache_manager.set_cached_response(question, raw_response)
            response_time = time.time() - start_time
            if self.logger:
                self.logger.log_question(question, raw_response, response_time, success=True)
            return raw_response
            
        except Exception as e:
            response_time = time.time() - start_time
            error_message = f"Erreur lors du traitement: {str(e)}"
            if self.logger:
                self.logger.log_question(question, "", response_time, success=False, error_message=error_message)
            return "Désolé, une erreur est survenue lors du traitement de votre question. Veuillez réessayer."
    
    def _get_weekly_summary(self):
        """Résumé de la semaine actuelle"""
        today = date.today()
        start_week = today - timedelta(days=today.weekday())
        end_week = start_week + timedelta(days=6)
        
        week_depenses = self.depenses.filter(date__range=[start_week, end_week])
        total = week_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = week_depenses.count()
        
        if count == 0:
            return f"📅 **Cette semaine** ({start_week.strftime('%d/%m')} - {end_week.strftime('%d/%m')})\n\nAucune dépense enregistrée cette semaine."
        
        # Catégorie principale de la semaine
        top_category = week_depenses.values('categorie__nom').annotate(
            total=Sum('montant')
        ).order_by('-total').first()
        
        response = f"📅 **Cette semaine** ({start_week.strftime('%d/%m')} - {end_week.strftime('%d/%m')})\n\n"
        response += f"💰 **Total dépensé :** {total:,.0f} FCFA\n"
        response += f"📊 **Nombre de dépenses :** {count}\n"
        
        if top_category:
            response += f"🏆 **Catégorie principale :** {top_category['categorie__nom']} ({top_category['total']:,.0f} FCFA)\n"
        
        # Moyenne par jour
        avg_per_day = total / 7
        response += f"📈 **Moyenne par jour :** {avg_per_day:,.0f} FCFA"
        
        return response
    
    def _get_monthly_summary(self):
        """Résumé du mois actuel"""
        now = datetime.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        end_of_month = (start_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        
        month_depenses = self.depenses.filter(date__range=[start_of_month.date(), end_of_month.date()])
        total = month_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = month_depenses.count()
        
        if count == 0:
            return f"📅 **Ce mois** ({start_of_month.strftime('%B %Y')})\n\nAucune dépense enregistrée ce mois."
        
        # Top 3 catégories
        top_categories = month_depenses.values('categorie__nom').annotate(
            total=Sum('montant')
        ).order_by('-total')[:3]
        
        response = f"📅 **Ce mois** ({start_of_month.strftime('%B %Y')})\n\n"
        response += f"💰 **Total dépensé :** {total:,.0f} FCFA\n"
        response += f"📊 **Nombre de dépenses :** {count}\n"
        
        if top_categories:
            response += f"\n🏆 **Top catégories :**\n"
            for i, cat in enumerate(top_categories, 1):
                percentage = (cat['total'] / total) * 100
                response += f"{i}. {cat['categorie__nom']} : {cat['total']:,.0f} FCFA ({percentage:.1f}%)\n"
        
        # Moyenne par jour
        days_in_month = (end_of_month - start_of_month).days + 1
        avg_per_day = total / days_in_month
        response += f"\n📈 **Moyenne par jour :** {avg_per_day:,.0f} FCFA"
        
        return response
    
    def _get_daily_summary(self):
        """Résumé d'aujourd'hui"""
        today = date.today()
        today_depenses = self.depenses.filter(date=today)
        total = today_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = today_depenses.count()
        
        if count == 0:
            return f"📅 **Aujourd'hui** ({today.strftime('%d/%m/%Y')})\n\nAucune dépense enregistrée aujourd'hui."
        
        response = f"📅 **Aujourd'hui** ({today.strftime('%d/%m/%Y')})\n\n"
        response += f"💰 **Total dépensé :** {total:,.0f} FCFA\n"
        response += f"📊 **Nombre de dépenses :** {count}\n"
        
        # Détail des dépenses
        if count <= 5:
            response += f"\n📝 **Détail des dépenses :**\n"
            for dep in today_depenses:
                response += f"• {dep.categorie.nom} : {dep.montant:,.0f} FCFA\n"
        
        return response
    
    def _get_category_analysis(self):
        """Analyse des catégories"""
        # Toutes les catégories avec leurs totaux
        categories = self.depenses.values('categorie__nom').annotate(
            total=Sum('montant'),
            count=Count('id')
        ).order_by('-total')
        
        if not categories:
            return "📊 **Analyse des catégories**\n\nAucune dépense enregistrée."
        
        total_all = sum(cat['total'] for cat in categories)
        
        response = f"📊 **Analyse des catégories**\n\n"
        response += f"💰 **Total général :** {total_all:,.0f} FCFA\n\n"
        
        response += f"🏆 **Répartition par catégorie :**\n"
        for i, cat in enumerate(categories, 1):
            percentage = (cat['total'] / total_all) * 100
            response += f"{i}. {cat['categorie__nom']} : {cat['total']:,.0f} FCFA ({percentage:.1f}%) - {cat['count']} dépense{'s' if cat['count'] > 1 else ''}\n"
        
        return response
    
    def _get_average_analysis(self):
        """Analyse des moyennes"""
        total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = self.depenses.count()
        
        if count == 0:
            return "📈 **Analyse des moyennes**\n\nAucune dépense enregistrée."
        
        # Moyenne par dépense
        avg_per_expense = total / count
        
        # Moyenne par jour (basée sur la période d'activité)
        first_expense = self.depenses.order_by('date').first()
        last_expense = self.depenses.order_by('date').last()
        
        if first_expense and last_expense:
            days_span = (last_expense.date - first_expense.date).days + 1
            avg_per_day = total / days_span
        else:
            avg_per_day = total
        
        response = f"📈 **Analyse des moyennes**\n\n"
        response += f"💰 **Total des dépenses :** {total:,.0f} FCFA\n"
        response += f"📊 **Nombre de dépenses :** {count}\n"
        response += f"📈 **Moyenne par dépense :** {avg_per_expense:,.0f} FCFA\n"
        
        if first_expense and last_expense:
            response += f"📅 **Période d'activité :** {first_expense.date.strftime('%d/%m/%Y')} - {last_expense.date.strftime('%d/%m/%Y')}\n"
            response += f"📈 **Moyenne par jour :** {avg_per_day:,.0f} FCFA"
        
        return response
    
    def _get_total_analysis(self):
        """Analyse du total général"""
        total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = self.depenses.count()
        
        if count == 0:
            return "💰 **Total général**\n\nAucune dépense enregistrée."
        
        response = f"💰 **Total général**\n\n"
        response += f"💵 **Montant total :** {total:,.0f} FCFA\n"
        response += f"📊 **Nombre de dépenses :** {count}\n"
        
        # Première et dernière dépense
        first_expense = self.depenses.order_by('date').first()
        last_expense = self.depenses.order_by('-date').first()
        
        if first_expense:
            response += f"📅 **Première dépense :** {first_expense.date.strftime('%d/%m/%Y')} - {first_expense.montant:,.0f} FCFA\n"
        if last_expense:
            response += f"📅 **Dernière dépense :** {last_expense.date.strftime('%d/%m/%Y')} - {last_expense.montant:,.0f} FCFA"
        
        return response
    
    def _get_general_summary(self):
        """Résumé général"""
        total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = self.depenses.count()
        
        if count == 0:
            return "📋 **Résumé général**\n\nAucune dépense enregistrée. Commencez par ajouter vos premières dépenses !"
        
        # Statistiques de base
        response = f"📋 **Résumé général**\n\n"
        response += f"💰 **Total des dépenses :** {total:,.0f} FCFA\n"
        response += f"📊 **Nombre de dépenses :** {count}\n"
        
        # Moyenne par dépense
        avg_per_expense = total / count
        response += f"📈 **Moyenne par dépense :** {avg_per_expense:,.0f} FCFA\n"
        
        # Top catégorie
        top_category = self.depenses.values('categorie__nom').annotate(
            total=Sum('montant')
        ).order_by('-total').first()
        
        if top_category:
            percentage = (top_category['total'] / total) * 100
            response += f"🏆 **Catégorie principale :** {top_category['categorie__nom']} ({top_category['total']:,.0f} FCFA - {percentage:.1f}%)\n"
        
        # Dépense la plus élevée
        highest_expense = self.depenses.order_by('-montant').first()
        if highest_expense:
            response += f"📈 **Plus grosse dépense :** {highest_expense.montant:,.0f} FCFA ({highest_expense.categorie.nom} - {highest_expense.date.strftime('%d/%m/%Y')})"
        
        return response
    
    def _get_recent_expenses(self):
        """Dépenses récentes"""
        recent = self.depenses.order_by('-date')[:5]
        
        if not recent:
            return "📝 **Dépenses récentes**\n\nAucune dépense enregistrée."
        
        response = f"📝 **Dépenses récentes**\n\n"
        for dep in recent:
            response += f"• {dep.date.strftime('%d/%m/%Y')} - {dep.categorie.nom} : {dep.montant:,.0f} FCFA\n"
        
        return response
    
    def _get_help_message(self):
        """Message d'aide"""
        return """🤖 **Assistant MonBudget** - Comment puis-je vous aider ?

Voici les questions que vous pouvez me poser :

📅 **Périodes :**
• "Combien ai-je dépensé cette semaine ?"
• "Donne-moi le résumé du mois d'octobre"
• "Quelles sont mes dépenses d'aujourd'hui ?"

📊 **Analyses :**
• "Quelle est ma plus grande catégorie de dépenses ?"
• "Quelle est ma dépense moyenne par jour ?"
• "Donne-moi le total de mes dépenses"

📝 **Détails :**
• "Montre-moi mes dépenses récentes"
• "Fais-moi un bilan général"
• "Quelle est ma catégorie principale ?"

💡 **Astuce :** Posez vos questions naturellement, je comprendrai !"""
    
    def _get_budget_analysis(self):
        """Analyse du budget et recommandations"""
        total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = self.depenses.count()
        
        if count == 0:
            return "💰 **Analyse du budget**\n\nAucune dépense enregistrée. Commencez par ajouter vos premières dépenses !"
        
        # Analyse des tendances
        recent_depenses = self.depenses.order_by('-date')[:10]
        if len(recent_depenses) >= 5:
            recent_total = sum(dep.montant for dep in recent_depenses)
            avg_recent = recent_total / len(recent_depenses)
            overall_avg = total / count
            
            if avg_recent > overall_avg * 1.2:
                trend = "📈 **Tendance :** Vos dépenses récentes sont en hausse (+20%)"
            elif avg_recent < overall_avg * 0.8:
                trend = "📉 **Tendance :** Vos dépenses récentes sont en baisse (-20%)"
            else:
                trend = "📊 **Tendance :** Vos dépenses sont stables"
        else:
            trend = "📊 **Tendance :** Pas assez de données pour analyser les tendances"
        
        # Recommandations
        recommendations = []
        
        # Analyse des catégories
        top_category = self.depenses.values('categorie__nom').annotate(
            total=Sum('montant')
        ).order_by('-total').first()
        
        if top_category:
            percentage = (top_category['total'] / total) * 100
            if percentage > 50:
                recommendations.append(f"💡 **Conseil :** {top_category['categorie__nom']} représente {percentage:.1f}% de vos dépenses. Considérez diversifier vos dépenses.")
        
        # Analyse des montants
        highest_expense = self.depenses.order_by('-montant').first()
        if highest_expense and highest_expense.montant > total * 0.3:
            recommendations.append(f"⚠️ **Attention :** Votre plus grosse dépense ({highest_expense.montant:,.0f} FCFA) représente plus de 30% du total.")
        
        response = f"💰 **Analyse du budget**\n\n"
        response += f"💵 **Total des dépenses :** {total:,.0f} FCFA\n"
        response += f"📊 **Nombre de dépenses :** {count}\n"
        response += f"📈 **Moyenne par dépense :** {total/count:,.0f} FCFA\n\n"
        response += f"{trend}\n\n"
        
        if recommendations:
            response += "🎯 **Recommandations :**\n"
            for rec in recommendations:
                response += f"{rec}\n"
        
        return response
    
    def _get_spending_patterns(self):
        """Analyse des patterns de dépenses"""
        try:
            # Analyse simplifiée par jour de la semaine
            depenses_by_weekday = []
            for depense in self.depenses:
                weekday = depense.date.weekday()  # 0=lundi, 6=dimanche
                depenses_by_weekday.append((weekday, depense.montant))
            
            # Grouper par jour
            weekday_totals = {}
            for weekday, montant in depenses_by_weekday:
                if weekday not in weekday_totals:
                    weekday_totals[weekday] = {'total': 0, 'count': 0}
                weekday_totals[weekday]['total'] += float(montant)
                weekday_totals[weekday]['count'] += 1
            
            response = "📊 **Patterns de dépenses**\n\n"
            
            if weekday_totals:
                response += "📅 **Par jour de la semaine :**\n"
                weekdays = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
                for weekday in sorted(weekday_totals.keys()):
                    day_name = weekdays[weekday]
                    total = weekday_totals[weekday]['total']
                    count = weekday_totals[weekday]['count']
                    response += f"• {day_name} : {total:,.0f} FCFA ({count} dépenses)\n"
            
            return response
            
        except Exception as e:
            return f"📊 **Patterns de dépenses**\n\nErreur lors de l'analyse des patterns: {str(e)}"
    
    def _get_financial_insights(self):
        """Insights financiers avancés"""
        total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
        count = self.depenses.count()
        
        if count == 0:
            return "💡 **Insights financiers**\n\nAucune donnée disponible pour l'analyse."
        
        # Calculs avancés
        avg_per_expense = total / count
        
        # Période d'activité
        first_expense = self.depenses.order_by('date').first()
        last_expense = self.depenses.order_by('-date').first()
        
        if first_expense and last_expense:
            days_span = (last_expense.date - first_expense.date).days + 1
            avg_per_day = total / days_span
        else:
            avg_per_day = total
        
        # Analyse des catégories
        categories = self.depenses.values('categorie__nom').annotate(
            total=Sum('montant'),
            count=Count('id')
        ).order_by('-total')
        
        # Diversification
        diversity_score = len(categories) / max(1, count) * 100
        
        response = f"💡 **Insights financiers**\n\n"
        response += f"📊 **Diversification :** {diversity_score:.1f}% (plus c'est élevé, mieux c'est)\n"
        response += f"📈 **Moyenne par jour :** {avg_per_day:,.0f} FCFA\n"
        response += f"💰 **Moyenne par dépense :** {avg_per_expense:,.0f} FCFA\n"
        
        if categories:
            top_3 = categories[:3]
            response += f"\n🏆 **Top 3 catégories :**\n"
            for i, cat in enumerate(top_3, 1):
                percentage = (cat['total'] / total) * 100
                response += f"{i}. {cat['categorie__nom']} : {cat['total']:,.0f} FCFA ({percentage:.1f}%)\n"
        
        # Conseils personnalisés
        if diversity_score < 30:
            response += f"\n💡 **Conseil :** Diversifiez vos dépenses ! Vous utilisez principalement {categories[0]['categorie__nom']}.\n"
        
        if avg_per_day > total * 0.1:
            response += f"\n⚠️ **Attention :** Vos dépenses quotidiennes sont élevées. Considérez un budget quotidien.\n"
        
        return response
