"""
Assistant IA Professionnel pour MonBudget
Version avancée avec analyse complète de la base de données
"""
from datetime import datetime, timedelta, date
from decimal import Decimal
from django.db.models import Sum, Count, Avg, Max, Min, Q
from django.utils import timezone
from .models import Depense, Categorie
import re
import random


class ProfessionalChatbot:
    def __init__(self, user):
        self.user = user
        self.depenses = Depense.objects.filter(utilisateur=user)
        # Les catégories ne sont pas liées à un utilisateur spécifique
        self.categories = Categorie.objects.all()
        # Mode concis pour réponses directes et brèves
        self.concise_mode = True
    
    def process_question(self, question):
        """
        Traite la question de l'utilisateur avec une analyse intelligente
        """
        try:
            question_lower = question.lower().strip()
            
            # Analyse intelligente des intentions
            intent = self._analyze_intent(question_lower)
            
            # Gérer les conversations courtoises (PRIORITÉ)
            if intent['type'] == 'greeting':
                return self._handle_greeting()
            elif intent['type'] == 'thanks':
                return self._handle_thanks()
            elif intent['type'] == 'goodbye':
                return self._handle_goodbye()
            elif intent['type'] == 'how_are_you':
                return self._handle_how_are_you()
            
            # Vérifier si la question est liée aux données financières
            if intent['type'] == 'invalid':
                return self._get_invalid_question_response(question)
            
            if intent['type'] == 'period_analysis':
                return self._handle_period_analysis(intent, question_lower)
            elif intent['type'] == 'category_analysis':
                return self._handle_category_analysis(intent, question_lower)
            elif intent['type'] == 'statistical_analysis':
                return self._handle_statistical_analysis(intent, question_lower)
            elif intent['type'] == 'comparison':
                return self._handle_comparison(intent, question_lower)
            elif intent['type'] == 'search':
                return self._handle_search(intent, question_lower)
            elif intent['type'] == 'trend_analysis':
                return self._handle_trend_analysis(intent, question_lower)
            elif intent['type'] == 'budget_analysis':
                return self._handle_budget_analysis(intent, question_lower)
            elif intent['type'] == 'help':
                return self._get_comprehensive_help()
            elif intent['type'] == 'recent':
                return self._get_recent_expenses()
            else:
                return self._handle_general_question(question_lower)
                
        except Exception as e:
            return f"❌ **Erreur technique**\n\nUne erreur est survenue lors du traitement de votre question. Veuillez réessayer ou reformuler votre demande.\n\n*Détails techniques : {str(e)}*"
    
    def _analyze_intent(self, question):
        """Analyse l'intention de la question avec détection de conversation"""
        intent = {'type': 'invalid', 'period': None, 'category': None, 'amount': None}
        
        # Détection des salutations et conversations courtoises (PRIORITÉ)
        question_lower = question.lower().strip()
        
        # Salutations
        greetings = ['salut', 'bonjour', 'bonsoir', 'bonne journée', 'bonne soirée', 
                    'hello', 'hi', 'hey', 'coucou', 'bon matin', 'bon après-midi']
        
        # Remerciements
        thanks = ['merci', 'merci beaucoup', 'thanks', 'thank you', 'remerciement', 
                 'je te remercie', 'je vous remercie']
        
        # Au revoir
        goodbye = ['au revoir', 'aurevoir', 'à bientôt', 'a bientot', 'bye', 'goodbye', 
                  'à plus', 'a plus', 'à tout à l\'heure', 'salut', 'à demain']
        
        # Présentation / Comment ça va
        how_are_you = ['comment ça va', 'comment ca va', 'ça va', 'ca va', 'comment allez-vous', 
                      'comment vas-tu', 'how are you', 'tout va bien']
        
        # Vérification des salutations
        if any(greeting in question_lower for greeting in greetings):
            intent['type'] = 'greeting'
            return intent
        
        # Vérification des remerciements
        if any(thank in question_lower for thank in thanks):
            intent['type'] = 'thanks'
            return intent
        
        # Vérification des au revoir
        if any(goodbye_word in question_lower for goodbye_word in goodbye):
            intent['type'] = 'goodbye'
            return intent
        
        # Vérification de "comment ça va"
        if any(phrase in question_lower for phrase in how_are_you):
            intent['type'] = 'how_are_you'
            return intent
        
        # Mots-clés financiers obligatoires
        financial_keywords = [
            'dépense', 'dépenses', 'argent', 'montant', 'somme', 'total', 'coût', 'coûts',
            'budget', 'financier', 'budgétaire', 'économique', 'frais', 'achat', 'achats',
            'catégorie', 'catégories', 'transport', 'alimentation', 'logement', 'loisirs',
            'santé', 'éducation', 'vêtements', 'restaurant', 'essence', 'internet',
            'semaine', 'mois', 'jour', 'année', 'période', 'temporel', 'chronologique',
            'moyenne', 'statistique', 'analyse', 'tendance', 'évolution', 'comparaison',
            'recherche', 'trouver', 'chercher', 'montrer', 'afficher', 'liste', 'détail',
            'récent', 'dernier', 'premier', 'plus', 'moins', 'grand', 'petit', 'élevé',
            'bas', 'maximum', 'minimum', 'somme', 'total', 'combien', 'quelle', 'quelles',
            'base', 'données', 'donnée', 'créer', 'syntaxe', 'sql', 'aide', 'help'
        ]
        
        # Vérifier si la question contient des mots-clés financiers
        question_lower = question.lower()
        has_financial_keywords = any(keyword in question_lower for keyword in financial_keywords)
        
        if not has_financial_keywords:
            return intent  # Type 'invalid' - pas de rapport avec les données financières
        
        # Détection des périodes
        if any(word in question_lower for word in ['semaine', 'cette semaine', 'semaine actuelle', '7 jours']):
            intent['type'] = 'period_analysis'
            intent['period'] = 'week'
        elif any(word in question_lower for word in ['mois', 'ce mois', 'mois actuel', '30 jours', 'octobre', 'novembre', 'décembre', 'janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre']):
            intent['type'] = 'period_analysis'
            intent['period'] = 'month'
        elif any(word in question_lower for word in ['aujourd\'hui', 'aujourd hui', 'ce jour']):
            intent['type'] = 'period_analysis'
            intent['period'] = 'day'
        elif any(word in question_lower for word in ['année', 'cette année', 'année actuelle']):
            intent['type'] = 'period_analysis'
            intent['period'] = 'year'
        
        # Détection des catégories
        elif any(word in question_lower for word in ['catégorie', 'catégories', 'plus grande', 'principale', 'top', 'transport', 'alimentation', 'logement', 'loisirs', 'santé', 'éducation']):
            intent['type'] = 'category_analysis'
        
        # Détection des analyses statistiques
        elif any(word in question_lower for word in ['moyenne', 'moyen', 'moyen par jour', 'statistique', 'analyse']):
            intent['type'] = 'statistical_analysis'
        
        # Détection des comparaisons
        elif any(word in question_lower for word in ['comparer', 'différence', 'plus que', 'moins que', 'comparaison']):
            intent['type'] = 'comparison'
        
        # Détection des recherches
        elif any(word in question_lower for word in ['chercher', 'trouver', 'montrer', 'liste', 'détail', 'recherche']):
            intent['type'] = 'search'
        
        # Détection des tendances
        elif any(word in question_lower for word in ['tendance', 'évolution', 'progression', 'augmentation', 'diminution']):
            intent['type'] = 'trend_analysis'
        
        # Détection du budget
        elif any(word in question_lower for word in ['budget', 'limite', 'objectif', 'économie', 'budgétaire']):
            intent['type'] = 'budget_analysis'
        
        # Détection de l'aide
        elif any(word in question_lower for word in ['aide', 'help', 'comment', 'que puis-je', 'utiliser']):
            intent['type'] = 'help'
        
        # Détection des questions générales sur les données
        elif any(word in question_lower for word in ['total', 'somme', 'combien', 'montant total', 'résumé', 'bilan', 'aperçu', 'synthèse']):
            intent['type'] = 'general'
        
        # Détection des dépenses récentes
        elif any(word in question_lower for word in ['dernière', 'récente', 'récentes', 'dernier', 'nouveau']):
            intent['type'] = 'recent'
        
        return intent
    
    def _handle_period_analysis(self, intent, question):
        """Gère les analyses par période"""
        period = intent['period']
        
        if period == 'week':
            return self._get_weekly_analysis()
        elif period == 'month':
            return self._get_monthly_analysis()
        elif period == 'day':
            return self._get_daily_analysis()
        elif period == 'year':
            return self._get_yearly_analysis()
        else:
            return self._get_general_summary()
    
    def _handle_category_analysis(self, intent, question):
        """Gère les analyses par catégorie"""
        return self._get_comprehensive_category_analysis()
    
    def _handle_statistical_analysis(self, intent, question):
        """Gère les analyses statistiques"""
        return self._get_statistical_analysis()
    
    def _handle_comparison(self, intent, question):
        """Gère les comparaisons"""
        return self._get_comparison_analysis()
    
    def _handle_search(self, intent, question):
        """Gère les recherches"""
        return self._get_search_results(question)
    
    def _handle_trend_analysis(self, intent, question):
        """Gère les analyses de tendances"""
        return self._get_trend_analysis()
    
    def _handle_budget_analysis(self, intent, question):
        """Gère les analyses de budget"""
        return self._get_budget_analysis()
    
    def _handle_general_question(self, question):
        """Gère les questions générales"""
        # Essayer de détecter des mots-clés spécifiques
        if any(word in question for word in ['total', 'somme', 'combien', 'montant total']):
            return self._get_total_analysis()
        elif any(word in question for word in ['résumé', 'bilan', 'aperçu', 'synthèse']):
            return self._get_general_summary()
        elif any(word in question for word in ['dernière', 'récente', 'récentes']):
            return self._get_recent_expenses()
        else:
            return self._get_intelligent_response(question)
    
    def _get_weekly_analysis(self):
        """Analyse complète de la semaine"""
        try:
            today = date.today()
            start_week = today - timedelta(days=today.weekday())
            end_week = start_week + timedelta(days=6)
            
            week_depenses = self.depenses.filter(date__range=[start_week, end_week])
            total = week_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = week_depenses.count()
            
            if count == 0:
                return "📅 **Cette semaine :** Aucune dépense."
            
            # Mode concis - réponse directe
            if self.concise_mode:
                avg_per_day = total / 7
                top_cat = week_depenses.values('categorie__nom').annotate(
                    total=Sum('montant')
                ).order_by('-total').first()
                
                if top_cat:
                    return f"📅 **Cette semaine :** {total:,.0f} FCFA ({count} dépenses, {avg_per_day:,.0f} FCFA/jour)\n🏆 **Top :** {top_cat['categorie__nom']} ({top_cat['total']:,.0f} FCFA)"
                return f"📅 **Cette semaine :** {total:,.0f} FCFA ({count} dépenses, {avg_per_day:,.0f} FCFA/jour)"
            
            # Mode détaillé (ancien code)
            avg_per_day = total / 7
            avg_per_expense = total / count if count > 0 else Decimal('0')
            
            top_categories = week_depenses.values('categorie__nom').annotate(
                total=Sum('montant'),
                count=Count('id')
            ).order_by('-total')[:3]
            
            highest_expense = week_depenses.order_by('-montant').first()
            
            response = f"""📅 **Analyse de la semaine** ({start_week.strftime('%d/%m')} - {end_week.strftime('%d/%m')})

💰 **Résumé financier :**
• Total dépensé : **{total:,.0f} FCFA**
• Nombre de dépenses : **{count}**
• Moyenne par jour : **{avg_per_day:,.0f} FCFA**
• Moyenne par dépense : **{avg_per_expense:,.0f} FCFA**

🏆 **Top catégories de la semaine :**"""
            
            for i, cat in enumerate(top_categories, 1):
                percentage = (cat['total'] / total) * 100
                response += f"\n{i}. **{cat['categorie__nom']}** : {cat['total']:,.0f} FCFA ({percentage:.1f}%) - {cat['count']} dépense{'s' if cat['count'] > 1 else ''}"
            
            if highest_expense:
                response += f"""

📈 **Dépense la plus élevée :**
• {highest_expense.categorie.nom} : **{highest_expense.montant:,.0f} FCFA** ({highest_expense.date.strftime('%d/%m')})"""
            
            prev_week_start = start_week - timedelta(days=7)
            prev_week_end = end_week - timedelta(days=7)
            prev_week_total = self.depenses.filter(date__range=[prev_week_start, prev_week_end]).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            
            if prev_week_total > 0:
                diff = total - prev_week_total
                percentage_change = (diff / prev_week_total) * 100
                trend = "📈 augmentation" if diff > 0 else "📉 diminution" if diff < 0 else "➡️ stable"
                response += f"""

📊 **Comparaison avec la semaine précédente :**
• Semaine précédente : {prev_week_total:,.0f} FCFA
• Évolution : {diff:+,.0f} FCFA ({percentage_change:+.1f}%) - {trend}"""
            
            return response
            
        except Exception as e:
            return f"❌ Erreur : {str(e)}"
    
    def _get_monthly_analysis(self):
        """Analyse complète du mois"""
        try:
            now = datetime.now()
            start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            end_of_month = (start_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
            
            month_depenses = self.depenses.filter(date__range=[start_of_month.date(), end_of_month.date()])
            total = month_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = month_depenses.count()
            
            if count == 0:
                return "📅 **Ce mois :** Aucune dépense."
            
            # Mode concis
            if self.concise_mode:
                days_in_month = (end_of_month - start_of_month).days + 1
                avg_per_day = total / days_in_month
                top_cat = month_depenses.values('categorie__nom').annotate(
                    total=Sum('montant')
                ).order_by('-total').first()
                
                if top_cat:
                    return f"📅 **Ce mois :** {total:,.0f} FCFA ({count} dépenses, {avg_per_day:,.0f} FCFA/jour)\n🏆 **Top :** {top_cat['categorie__nom']} ({top_cat['total']:,.0f} FCFA)"
                return f"📅 **Ce mois :** {total:,.0f} FCFA ({count} dépenses, {avg_per_day:,.0f} FCFA/jour)"
            
            # Mode détaillé (ancien code)
            days_in_month = (end_of_month - start_of_month).days + 1
            avg_per_day = total / days_in_month
            avg_per_expense = total / count if count > 0 else Decimal('0')
            
            top_categories = month_depenses.values('categorie__nom').annotate(
                total=Sum('montant'),
                count=Count('id')
            ).order_by('-total')[:5]
            
            response = f"""📅 **Analyse du mois** ({start_of_month.strftime('%B %Y')})

💰 **Résumé financier :**
• Total dépensé : **{total:,.0f} FCFA**
• Nombre de dépenses : **{count}**
• Moyenne par jour : **{avg_per_day:,.0f} FCFA**
• Moyenne par dépense : **{avg_per_expense:,.0f} FCFA**

🏆 **Top catégories du mois :**"""
            
            for i, cat in enumerate(top_categories, 1):
                percentage = (cat['total'] / total) * 100
                response += f"\n{i}. **{cat['categorie__nom']}** : {cat['total']:,.0f} FCFA ({percentage:.1f}%) - {cat['count']} dépense{'s' if cat['count'] > 1 else ''}"
            
            prev_month_start = (start_of_month - timedelta(days=1)).replace(day=1)
            prev_month_end = start_of_month - timedelta(days=1)
            prev_month_total = self.depenses.filter(date__range=[prev_month_start.date(), prev_month_end.date()]).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            
            if prev_month_total > 0:
                diff = total - prev_month_total
                percentage_change = (diff / prev_month_total) * 100
                trend = "📈 augmentation" if diff > 0 else "📉 diminution" if diff < 0 else "➡️ stable"
                response += f"""

📊 **Comparaison avec le mois précédent :**
• Mois précédent : {prev_month_total:,.0f} FCFA
• Évolution : {diff:+,.0f} FCFA ({percentage_change:+.1f}%) - {trend}"""
            
            return response
            
        except Exception as e:
            return f"❌ Erreur : {str(e)}"
    
    def _get_daily_analysis(self):
        """Analyse complète du jour"""
        try:
            today = date.today()
            today_depenses = self.depenses.filter(date=today)
            total = today_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = today_depenses.count()
            
            if count == 0:
                return "📅 **Aujourd'hui :** Aucune dépense."
            
            # Mode concis
            if self.concise_mode:
                top_cat = today_depenses.values('categorie__nom').annotate(
                    total=Sum('montant')
                ).order_by('-total').first()
                
                if top_cat:
                    return f"📅 **Aujourd'hui :** {total:,.0f} FCFA ({count} dépenses)\n🏆 **Top :** {top_cat['categorie__nom']} ({top_cat['total']:,.0f} FCFA)"
                return f"📅 **Aujourd'hui :** {total:,.0f} FCFA ({count} dépenses)"
            
            # Mode détaillé (ancien code)
            # Statistiques détaillées
            avg_per_expense = total / count if count > 0 else Decimal('0')
            
            # Répartition par catégorie
            categories_today = today_depenses.values('categorie__nom').annotate(
                total=Sum('montant'),
                count=Count('id')
            ).order_by('-total')
            
            response = f"""📅 **Analyse d'aujourd'hui** ({today.strftime('%d/%m/%Y')})

💰 **Résumé financier :**
• Total dépensé : **{total:,.0f} FCFA**
• Nombre de dépenses : **{count}**
• Moyenne par dépense : **{avg_per_expense:,.0f} FCFA**

📊 **Répartition par catégorie :**"""
            
            for cat in categories_today:
                percentage = (cat['total'] / total) * 100
                response += f"\n• **{cat['categorie__nom']}** : {cat['total']:,.0f} FCFA ({percentage:.1f}%) - {cat['count']} dépense{'s' if cat['count'] > 1 else ''}"
            
            # Détail des dépenses si peu nombreuses
            if count <= 10:
                response += f"""

📝 **Détail des dépenses :**"""
                for dep in today_depenses.order_by('-montant'):
                    response += f"\n• {dep.categorie.nom} : **{dep.montant:,.0f} FCFA**"
                    if dep.description:
                        response += f" - {dep.description}"
            
            # Comparaison avec hier
            yesterday = today - timedelta(days=1)
            yesterday_total = self.depenses.filter(date=yesterday).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            
            if yesterday_total > 0:
                diff = total - yesterday_total
                percentage_change = (diff / yesterday_total) * 100
                trend = "📈 augmentation" if diff > 0 else "📉 diminution" if diff < 0 else "➡️ stable"
                response += f"""

📊 **Comparaison avec hier :**
• Hier : {yesterday_total:,.0f} FCFA
• Évolution : {diff:+,.0f} FCFA ({percentage_change:+.1f}%) - {trend}"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse quotidienne**\n\n{str(e)}"
    
    def _get_yearly_analysis(self):
        """Analyse complète de l'année"""
        try:
            now = datetime.now()
            start_of_year = now.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
            end_of_year = now.replace(month=12, day=31, hour=23, minute=59, second=59, microsecond=999999)
            
            year_depenses = self.depenses.filter(date__range=[start_of_year.date(), end_of_year.date()])
            total = year_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = year_depenses.count()
            
            if count == 0:
                return f"""📅 **Analyse de l'année** ({start_of_year.year})

🔍 **Résultat :** Aucune dépense enregistrée cette année.

💡 **Suggestion :** Commencez par enregistrer vos premières dépenses de l'année."""
            
            # Statistiques détaillées
            days_in_year = 365
            avg_per_day = total / days_in_year
            avg_per_expense = total / count if count > 0 else Decimal('0')
            
            # Top 10 catégories de l'année
            top_categories = year_depenses.values('categorie__nom').annotate(
                total=Sum('montant'),
                count=Count('id')
            ).order_by('-total')[:10]
            
            response = f"""📅 **Analyse de l'année** ({start_of_year.year})

💰 **Résumé financier :**
• Total dépensé : **{total:,.0f} FCFA**
• Nombre de dépenses : **{count}**
• Moyenne par jour : **{avg_per_day:,.0f} FCFA**
• Moyenne par dépense : **{avg_per_expense:,.0f} FCFA**

🏆 **Top catégories de l'année :**"""
            
            for i, cat in enumerate(top_categories, 1):
                percentage = (cat['total'] / total) * 100
                response += f"\n{i}. **{cat['categorie__nom']}** : {cat['total']:,.0f} FCFA ({percentage:.1f}%) - {cat['count']} dépense{'s' if cat['count'] > 1 else ''}"
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse annuelle**\n\n{str(e)}"
    
    def _get_comprehensive_category_analysis(self):
        """Analyse complète des catégories"""
        try:
            # Toutes les catégories avec leurs statistiques
            categories = self.depenses.values('categorie__nom').annotate(
                total=Sum('montant'),
                count=Count('id'),
                avg=Avg('montant'),
                max=Max('montant'),
                min=Min('montant')
            ).order_by('-total')
            
            if not categories:
                return "📊 **Catégories :** Aucune dépense."
            
            total_all = sum(cat['total'] for cat in categories)
            
            # Mode concis
            if self.concise_mode:
                top_cat = categories[0]
                percentage = (top_cat['total'] / total_all) * 100
                return f"📊 **Plus grande catégorie :** {top_cat['categorie__nom']}\n💰 **Total :** {top_cat['total']:,.0f} FCFA ({percentage:.1f}%) - {top_cat['count']} dépenses"
            
            # Mode détaillé (ancien code)
            response = f"""📊 **Analyse complète des catégories**

💰 **Résumé général :**
• Total des dépenses : **{total_all:,.0f} FCFA**
• Nombre de catégories utilisées : **{len(categories)}**
• Nombre total de dépenses : **{sum(cat['count'] for cat in categories)}**

🏆 **Répartition détaillée par catégorie :**"""
            
            for i, cat in enumerate(categories, 1):
                percentage = (cat['total'] / total_all) * 100
                response += f"""

**{i}. {cat['categorie__nom']}**
• Total : **{cat['total']:,.0f} FCFA** ({percentage:.1f}%)
• Nombre de dépenses : **{cat['count']}**
• Moyenne par dépense : **{cat['avg']:,.0f} FCFA**
• Plus grosse dépense : **{cat['max']:,.0f} FCFA**
• Plus petite dépense : **{cat['min']:,.0f} FCFA**"""
            
            response += f"""

📈 **Insights :**
• **Catégorie dominante :** {categories[0]['categorie__nom']} ({categories[0]['total']:,.0f} FCFA - {(categories[0]['total']/total_all)*100:.1f}%)
• **Catégorie la plus fréquente :** {max(categories, key=lambda x: x['count'])['categorie__nom']} ({max(categories, key=lambda x: x['count'])['count']} dépenses)
• **Catégorie avec la plus grosse dépense :** {max(categories, key=lambda x: x['max'])['categorie__nom']} ({max(categories, key=lambda x: x['max'])['max']:,.0f} FCFA)"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse des catégories**\n\n{str(e)}"
    
    def _get_statistical_analysis(self):
        """Analyse statistique complète"""
        try:
            total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = self.depenses.count()
            
            if count == 0:
                return """📈 **Analyse statistique**

🔍 **Résultat :** Aucune dépense enregistrée.

💡 **Suggestion :** Ajoutez des dépenses pour voir les statistiques."""
            
            # Statistiques de base
            stats = self.depenses.aggregate(
                total=Sum('montant'),
                count=Count('id'),
                avg=Avg('montant'),
                max=Max('montant'),
                min=Min('montant')
            )
            
            # Moyenne par jour (basée sur la période d'activité)
            first_expense = self.depenses.order_by('date').first()
            last_expense = self.depenses.order_by('date').last()
            
            if first_expense and last_expense:
                days_span = (last_expense.date - first_expense.date).days + 1
                avg_per_day = total / days_span
            else:
                avg_per_day = total
            
            # Analyse des montants
            montants = [dep.montant for dep in self.depenses]
            montants.sort()
            
            # Quartiles
            q1_index = int(len(montants) * 0.25)
            q3_index = int(len(montants) * 0.75)
            median_index = int(len(montants) * 0.5)
            
            q1 = montants[q1_index] if q1_index < len(montants) else montants[0]
            median = montants[median_index] if median_index < len(montants) else montants[0]
            q3 = montants[q3_index] if q3_index < len(montants) else montants[-1]
            
            response = f"""📈 **Analyse statistique complète**

💰 **Statistiques de base :**
• Total des dépenses : **{stats['total']:,.0f} FCFA**
• Nombre de dépenses : **{stats['count']}**
• Moyenne par dépense : **{stats['avg']:,.0f} FCFA**
• Plus grosse dépense : **{stats['max']:,.0f} FCFA**
• Plus petite dépense : **{stats['min']:,.0f} FCFA**

📊 **Analyse des quartiles :**
• Premier quartile (Q1) : **{q1:,.0f} FCFA**
• Médiane (Q2) : **{median:,.0f} FCFA**
• Troisième quartile (Q3) : **{q3:,.0f} FCFA**

📅 **Analyse temporelle :**"""
            
            if first_expense and last_expense:
                response += f"""
• Période d'activité : {first_expense.date.strftime('%d/%m/%Y')} - {last_expense.date.strftime('%d/%m/%Y')}
• Nombre de jours : **{days_span}**
• Moyenne par jour : **{avg_per_day:,.0f} FCFA**"""
            
            # Analyse des catégories
            categories_count = self.depenses.values('categorie__nom').distinct().count()
            response += f"""

🏷️ **Analyse des catégories :**
• Nombre de catégories utilisées : **{categories_count}**
• Moyenne de dépenses par catégorie : **{count/categories_count:.1f}**"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse statistique**\n\n{str(e)}"
    
    def _get_comparison_analysis(self):
        """Analyse comparative"""
        try:
            # Comparaison mois actuel vs mois précédent
            now = datetime.now()
            current_month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            current_month_end = (current_month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)
            
            prev_month_start = (current_month_start - timedelta(days=1)).replace(day=1)
            prev_month_end = current_month_start - timedelta(days=1)
            
            current_month_total = self.depenses.filter(date__range=[current_month_start.date(), current_month_end.date()]).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            prev_month_total = self.depenses.filter(date__range=[prev_month_start.date(), prev_month_end.date()]).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            
            # Comparaison semaine actuelle vs semaine précédente
            today = date.today()
            current_week_start = today - timedelta(days=today.weekday())
            current_week_end = current_week_start + timedelta(days=6)
            
            prev_week_start = current_week_start - timedelta(days=7)
            prev_week_end = current_week_end - timedelta(days=7)
            
            current_week_total = self.depenses.filter(date__range=[current_week_start, current_week_end]).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            prev_week_total = self.depenses.filter(date__range=[prev_week_start, prev_week_end]).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            
            response = f"""📊 **Analyse comparative**

📅 **Comparaison mensuelle :**
• Mois actuel ({current_month_start.strftime('%B %Y')}) : **{current_month_total:,.0f} FCFA**
• Mois précédent ({prev_month_start.strftime('%B %Y')}) : **{prev_month_total:,.0f} FCFA**"""
            
            if prev_month_total > 0:
                month_diff = current_month_total - prev_month_total
                month_percentage = (month_diff / prev_month_total) * 100
                month_trend = "📈 augmentation" if month_diff > 0 else "📉 diminution" if month_diff < 0 else "➡️ stable"
                response += f"""
• Évolution : **{month_diff:+,.0f} FCFA** ({month_percentage:+.1f}%) - {month_trend}"""
            else:
                response += f"""
• Évolution : **Nouveau mois** (pas de données précédentes)"""
            
            response += f"""

📅 **Comparaison hebdomadaire :**
• Semaine actuelle ({current_week_start.strftime('%d/%m')} - {current_week_end.strftime('%d/%m')}) : **{current_week_total:,.0f} FCFA**
• Semaine précédente ({prev_week_start.strftime('%d/%m')} - {prev_week_end.strftime('%d/%m')}) : **{prev_week_total:,.0f} FCFA**"""
            
            if prev_week_total > 0:
                week_diff = current_week_total - prev_week_total
                week_percentage = (week_diff / prev_week_total) * 100
                week_trend = "📈 augmentation" if week_diff > 0 else "📉 diminution" if week_diff < 0 else "➡️ stable"
                response += f"""
• Évolution : **{week_diff:+,.0f} FCFA** ({week_percentage:+.1f}%) - {week_trend}"""
            else:
                response += f"""
• Évolution : **Nouvelle semaine** (pas de données précédentes)"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse comparative**\n\n{str(e)}"
    
    def _get_search_results(self, question):
        """Résultats de recherche intelligente"""
        try:
            # Extraire des mots-clés de la question
            keywords = re.findall(r'\b\w+\b', question.lower())
            
            # Recherche par catégorie
            category_results = []
            for keyword in keywords:
                if len(keyword) > 2:  # Ignorer les mots trop courts
                    matching_categories = self.categories.filter(nom__icontains=keyword)
                    for cat in matching_categories:
                        cat_depenses = self.depenses.filter(categorie=cat)
                        total = cat_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
                        count = cat_depenses.count()
                        if count > 0:
                            category_results.append({
                                'category': cat.nom,
                                'total': total,
                                'count': count
                            })
            
            # Recherche par description
            description_results = []
            for keyword in keywords:
                if len(keyword) > 2:
                    matching_depenses = self.depenses.filter(description__icontains=keyword)
                    if matching_depenses.exists():
                        total = matching_depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
                        count = matching_depenses.count()
                        description_results.append({
                            'keyword': keyword,
                            'total': total,
                            'count': count
                        })
            
            response = f"""🔍 **Résultats de recherche** pour "{question}"

📊 **Recherche par catégorie :**"""
            
            if category_results:
                for result in category_results[:5]:  # Limiter à 5 résultats
                    response += f"""
• **{result['category']}** : {result['total']:,.0f} FCFA ({result['count']} dépense{'s' if result['count'] > 1 else ''})"""
            else:
                response += f"""
• Aucun résultat trouvé pour les catégories"""
            
            response += f"""

📝 **Recherche par description :**"""
            
            if description_results:
                for result in description_results[:5]:  # Limiter à 5 résultats
                    response += f"""
• **"{result['keyword']}"** : {result['total']:,.0f} FCFA ({result['count']} dépense{'s' if result['count'] > 1 else ''})"""
            else:
                response += f"""
• Aucun résultat trouvé pour les descriptions"""
            
            if not category_results and not description_results:
                response += f"""

💡 **Suggestion :** Essayez avec d'autres mots-clés ou consultez l'aide pour voir les questions possibles."""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur de recherche**\n\n{str(e)}"
    
    def _get_trend_analysis(self):
        """Analyse des tendances"""
        try:
            # Analyse des 6 derniers mois
            now = datetime.now()
            six_months_ago = now - timedelta(days=180)
            
            monthly_trends = []
            for i in range(6):
                month_start = (now - timedelta(days=30*i)).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                month_end = (month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)
                
                month_total = self.depenses.filter(date__range=[month_start.date(), month_end.date()]).aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
                monthly_trends.append({
                    'month': month_start.strftime('%B %Y'),
                    'total': month_total
                })
            
            # Calculer la tendance générale
            totals = [trend['total'] for trend in monthly_trends if trend['total'] > 0]
            if len(totals) >= 2:
                first_half = sum(totals[:len(totals)//2])
                second_half = sum(totals[len(totals)//2:])
                trend_direction = "📈 croissance" if second_half > first_half else "📉 décroissance" if second_half < first_half else "➡️ stable"
            else:
                trend_direction = "➡️ données insuffisantes"
            
            response = f"""📈 **Analyse des tendances**

📊 **Évolution sur 6 mois :**"""
            
            for trend in reversed(monthly_trends):  # Afficher du plus récent au plus ancien
                if trend['total'] > 0:
                    response += f"""
• **{trend['month']}** : {trend['total']:,.0f} FCFA"""
            
            response += f"""

🎯 **Tendance générale :** {trend_direction}

💡 **Recommandations :**"""
            
            if trend_direction == "📈 croissance":
                response += f"""
• Vos dépenses sont en augmentation
• Considérez revoir votre budget
• Identifiez les catégories qui augmentent le plus"""
            elif trend_direction == "📉 décroissance":
                response += f"""
• Excellente maîtrise de vos dépenses !
• Continuez sur cette lancée
• Vous êtes sur la bonne voie"""
            else:
                response += f"""
• Vos dépenses sont stables
• Maintenez cette régularité
• Surveillez les variations saisonnières"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse des tendances**\n\n{str(e)}"
    
    def _get_budget_analysis(self):
        """Analyse de budget"""
        try:
            # Calculer les moyennes pour estimer un budget
            total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = self.depenses.count()
            
            if count == 0:
                return """💰 **Analyse de budget**

🔍 **Résultat :** Aucune dépense enregistrée.

💡 **Suggestion :** Enregistrez vos dépenses pour analyser votre budget."""
            
            # Moyenne mensuelle basée sur les données
            first_expense = self.depenses.order_by('date').first()
            last_expense = self.depenses.order_by('date').last()
            
            if first_expense and last_expense:
                days_span = (last_expense.date - first_expense.date).days + 1
                monthly_estimate = (total / days_span) * 30
            else:
                monthly_estimate = total
            
            # Analyse par catégorie pour le budget
            categories = self.depenses.values('categorie__nom').annotate(
                total=Sum('montant'),
                count=Count('id')
            ).order_by('-total')
            
            total_all = sum(cat['total'] for cat in categories)
            
            response = f"""💰 **Analyse de budget**

📊 **Estimation budgétaire :**
• Total dépensé : **{total:,.0f} FCFA**
• Estimation mensuelle : **{monthly_estimate:,.0f} FCFA**
• Nombre de dépenses : **{count}**

🏷️ **Répartition budgétaire par catégorie :**"""
            
            for cat in categories:
                percentage = (cat['total'] / total_all) * 100
                monthly_cat_estimate = (cat['total'] / days_span) * 30 if first_expense and last_expense else cat['total']
                response += f"""
• **{cat['categorie__nom']}** : {cat['total']:,.0f} FCFA ({percentage:.1f}%) - Estimation mensuelle : {monthly_cat_estimate:,.0f} FCFA"""
            
            response += f"""

💡 **Recommandations budgétaires :**
• **Catégorie principale** : {categories[0]['categorie__nom']} ({(categories[0]['total']/total_all)*100:.1f}% du budget)
• **Surveillance** : Surveillez les catégories qui représentent plus de 30% de vos dépenses
• **Optimisation** : Considérez réduire les dépenses dans les catégories les plus coûteuses"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse budgétaire**\n\n{str(e)}"
    
    def _get_intelligent_response(self, question):
        """Réponse intelligente pour les questions non reconnues"""
        try:
            # Essayer de détecter des patterns dans la question
            if any(word in question for word in ['combien', 'montant', 'total', 'somme']):
                return self._get_total_analysis()
            elif any(word in question for word in ['récent', 'dernier', 'nouveau']):
                return self._get_recent_expenses()
            elif any(word in question for word in ['général', 'global', 'tout']):
                return self._get_general_summary()
            else:
                return f"""🤖 **Assistant MonBudget**

Je n'ai pas pu comprendre votre question : "{question}"

💡 **Suggestions :**
• Posez votre question plus simplement
• Utilisez des mots-clés comme "semaine", "mois", "catégorie", "total"
• Consultez l'aide pour voir les questions possibles

🔍 **Exemples de questions :**
• "Combien ai-je dépensé cette semaine ?"
• "Quelle est ma plus grande catégorie ?"
• "Donne-moi le résumé du mois"
• "Montre-moi mes dépenses récentes"

❓ **Besoin d'aide ?** Tapez "aide" pour voir toutes les possibilités."""
                
        except Exception as e:
            return f"❌ **Erreur de traitement**\n\n{str(e)}"
    
    def _get_total_analysis(self):
        """Analyse du total général"""
        try:
            total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = self.depenses.count()
            
            if count == 0:
                return """💰 **Total général**

🔍 **Résultat :** Aucune dépense enregistrée.

💡 **Suggestion :** Commencez par ajouter vos premières dépenses."""
            
            response = f"""💰 **Total général**

💵 **Montant total :** **{total:,.0f} FCFA**
📊 **Nombre de dépenses :** **{count}**

📅 **Période d'activité :**"""
            
            first_expense = self.depenses.order_by('date').first()
            last_expense = self.depenses.order_by('-date').first()
            
            if first_expense:
                response += f"""
• Première dépense : {first_expense.date.strftime('%d/%m/%Y')} - {first_expense.montant:,.0f} FCFA"""
            if last_expense:
                response += f"""
• Dernière dépense : {last_expense.date.strftime('%d/%m/%Y')} - {last_expense.montant:,.0f} FCFA"""
            
            # Moyenne par dépense
            avg_per_expense = total / count
            response += f"""

📈 **Statistiques :**
• Moyenne par dépense : **{avg_per_expense:,.0f} FCFA**"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur d'analyse du total**\n\n{str(e)}"
    
    def _get_general_summary(self):
        """Résumé général complet"""
        try:
            total = self.depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
            count = self.depenses.count()
            
            if count == 0:
                return """📋 **Résumé général**

🔍 **Résultat :** Aucune dépense enregistrée.

💡 **Suggestion :** Commencez par ajouter vos premières dépenses pour voir le résumé complet."""
            
            # Statistiques de base
            response = f"""📋 **Résumé général**

💰 **Résumé financier :**
• Total des dépenses : **{total:,.0f} FCFA**
• Nombre de dépenses : **{count}**
• Moyenne par dépense : **{total/count:,.0f} FCFA**

🏆 **Catégorie principale :**"""
            
            # Top catégorie
            top_category = self.depenses.values('categorie__nom').annotate(
                total=Sum('montant')
            ).order_by('-total').first()
            
            if top_category:
                percentage = (top_category['total'] / total) * 100
                response += f"""
• {top_category['categorie__nom']} : {top_category['total']:,.0f} FCFA ({percentage:.1f}%)"""
            
            # Dépense la plus élevée
            highest_expense = self.depenses.order_by('-montant').first()
            if highest_expense:
                response += f"""

📈 **Plus grosse dépense :**
• {highest_expense.categorie.nom} : **{highest_expense.montant:,.0f} FCFA** ({highest_expense.date.strftime('%d/%m/%Y')})"""
            
            # Dépense la plus petite
            lowest_expense = self.depenses.order_by('montant').first()
            if lowest_expense:
                response += f"""

📉 **Plus petite dépense :**
• {lowest_expense.categorie.nom} : **{lowest_expense.montant:,.0f} FCFA** ({lowest_expense.date.strftime('%d/%m/%Y')})"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur du résumé général**\n\n{str(e)}"
    
    def _get_recent_expenses(self):
        """Dépenses récentes détaillées"""
        try:
            recent = self.depenses.order_by('-date')[:10]
            
            if not recent:
                return """📝 **Dépenses récentes**

🔍 **Résultat :** Aucune dépense enregistrée.

💡 **Suggestion :** Ajoutez vos premières dépenses pour voir l'historique."""
            
            response = f"""📝 **Dépenses récentes** (10 dernières)

📊 **Liste détaillée :**"""
            
            for i, dep in enumerate(recent, 1):
                response += f"""
**{i}.** {dep.date.strftime('%d/%m/%Y')} - **{dep.categorie.nom}** : {dep.montant:,.0f} FCFA"""
                if dep.description:
                    response += f" - {dep.description}"
            
            # Statistiques des dépenses récentes
            recent_total = sum(dep.montant for dep in recent)
            recent_avg = recent_total / len(recent)
            
            response += f"""

📈 **Statistiques des dépenses récentes :**
• Total des 10 dernières : **{recent_total:,.0f} FCFA**
• Moyenne : **{recent_avg:,.0f} FCFA**"""
            
            return response
            
        except Exception as e:
            return f"❌ **Erreur des dépenses récentes**\n\n{str(e)}"
    
    def _handle_greeting(self):
        """Gère les salutations de manière amicale et professionnelle"""
        # Détecter l'heure pour personnaliser la salutation
        current_hour = timezone.now().hour
        
        if current_hour < 12:
            greeting_time = "bonjour"
            emoji = "🌅"
        elif current_hour < 18:
            greeting_time = "bonjour"
            emoji = "☀️"
        else:
            greeting_time = "bonsoir"
            emoji = "🌙"
        
        # Statistiques rapides pour rendre la salutation utile
        total_depenses = self.depenses.count()
        today_count = self.depenses.filter(date=timezone.now().date()).count()
        
        # Construire les suffixes de pluriel
        depense_suffix = "s" if total_depenses > 1 else ""
        enregistree_suffix = "s" if total_depenses > 1 else ""
        
        # Mode concis
        if self.concise_mode:
            if today_count > 0:
                today_total = self.depenses.filter(date=timezone.now().date()).aggregate(
                    total=Sum('montant')
                )['total'] or 0
                return f"{emoji} **{greeting_time.capitalize()} !** 👋\n\n📊 **Total :** {total_depenses} dépenses | Aujourd'hui : {today_total:,.0f} FCFA\n\n💡 Posez vos questions sur vos dépenses !"
            return f"{emoji} **{greeting_time.capitalize()} !** 👋\n\n📊 **Total :** {total_depenses} dépenses enregistrées\n\n💡 Posez vos questions sur vos dépenses !"
        
        # Mode détaillé (ancien code)
        response = f"""{emoji} **{greeting_time.capitalize()} !** Bienvenue dans MonBudget 👋

Je suis votre assistant financier intelligent. Je peux vous aider à analyser vos dépenses et répondre à toutes vos questions budgétaires.

📊 **Votre situation actuelle :**
• **{total_depenses}** dépense{depense_suffix} enregistrée{enregistree_suffix}
"""
        
        if today_count > 0:
            today_total = self.depenses.filter(date=timezone.now().date()).aggregate(
                total=Sum('montant')
            )['total'] or 0
            today_suffix = "s" if today_count > 1 else ""
            response += f"• **{today_count}** dépense{today_suffix} aujourd'hui ({today_total:,.0f} FCFA)\n"
        else:
            response += "• Aucune dépense aujourd'hui\n"
        
        response += """
💡 **Que souhaitez-vous savoir ?**
• "Combien ai-je dépensé cette semaine ?"
• "Quelle est ma plus grande catégorie ?"
• "Montre-moi mes dépenses récentes"
• "aide" pour voir toutes les possibilités

Je suis là pour vous aider ! 🚀"""
        
        return response
    
    def _handle_thanks(self):
        """Gère les remerciements"""
        if self.concise_mode:
            responses = ["👍 De rien !", "😊 Avec plaisir !", "🎉 Pas de problème !"]
            return random.choice(responses)
        
        responses = [
            """👍 **De rien !** C'est un plaisir de vous aider.

N'hésitez pas si vous avez d'autres questions sur vos dépenses ! 💼""",
            
            """😊 **Avec plaisir !** 

Je reste disponible pour toute autre question sur votre budget. N'hésitez pas ! 📊""",
            
            """🎉 **Toujours heureux de vous aider !**

Si vous avez besoin d'autres informations sur vos dépenses, je suis là ! 💰"""
        ]
        
        return random.choice(responses)
    
    def _handle_goodbye(self):
        """Gère les au revoir"""
        if self.concise_mode:
            responses = ["👋 Au revoir !", "👋 À bientôt !", "👋 À plus !"]
            return random.choice(responses)
        
        responses = [
            """👋 **Au revoir !** 

Bon courage dans la gestion de votre budget ! À bientôt ! 💼""",
            
            """👋 **À bientôt !** 

N'oubliez pas de suivre vos dépenses régulièrement. Bonne journée ! 📊""",
            
            """👋 **À plus tard !** 

Prenez soin de vos finances. Revenez quand vous voulez ! 💰"""
        ]
        
        return random.choice(responses)
    
    def _handle_how_are_you(self):
        """Gère les questions sur l'état de l'assistant"""
        # Mode concis
        if self.concise_mode:
            return "😊 **Je vais bien, merci !** Comment puis-je vous aider avec vos dépenses ?"
        
        # Mode détaillé (ancien code)
        recent_week = self.depenses.filter(
            date__gte=timezone.now().date() - timedelta(days=7)
        ).count()
        
        response = """😊 **Je vais très bien, merci !**

Je suis prêt à analyser vos données financières et répondre à toutes vos questions.

📊 **Statistiques rapides :**
"""
        
        if recent_week > 0:
            week_total = self.depenses.filter(
                date__gte=timezone.now().date() - timedelta(days=7)
            ).aggregate(total=Sum('montant'))['total'] or 0
            week_suffix = "s" if recent_week > 1 else ""
            response += f"• **{recent_week}** dépense{week_suffix} cette semaine ({week_total:,.0f} FCFA)\n"
        else:
            response += "• Aucune dépense cette semaine\n"
        
        response += """
💡 **Comment puis-je vous aider ?**
• Analysez vos dépenses par période
• Comparez vos catégories
• Obtenez des statistiques détaillées
• Recherchez des dépenses spécifiques

Dites-moi ce que vous souhaitez savoir ! 🚀"""
        
        return response
    
    def _get_invalid_question_response(self, question):
        """Réponse pour les questions non liées aux données financières"""
        return f"""❌ **Question non liée aux données financières**

Votre question : "{question}"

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
• "Quelles sont mes dépenses d'aujourd'hui ?"
• "Quelle est ma dépense moyenne par jour ?"
• "Montre-moi mes dépenses récentes"

❓ **Besoin d'aide ?** Tapez "aide" pour voir toutes les questions possibles."""

    def _get_comprehensive_help(self):
        """Aide complète et professionnelle"""
        return """🤖 **Assistant MonBudget - Guide Complet**

Bienvenue dans votre assistant financier intelligent ! Je peux analyser toutes vos données de dépenses et répondre à vos questions de manière professionnelle.

📅 **ANALYSES TEMPORELLES :**
• "Combien ai-je dépensé cette semaine ?"
• "Donne-moi le résumé du mois d'octobre"
• "Quelles sont mes dépenses d'aujourd'hui ?"
• "Analyse de l'année"
• "Comparaison avec le mois précédent"

📊 **ANALYSES STATISTIQUES :**
• "Quelle est ma dépense moyenne par jour ?"
• "Donne-moi les statistiques complètes"
• "Quelle est ma plus grosse dépense ?"
• "Analyse des quartiles"

🏷️ **ANALYSES PAR CATÉGORIE :**
• "Quelle est ma plus grande catégorie de dépenses ?"
• "Analyse complète des catégories"
• "Top 5 des catégories"
• "Répartition par catégorie"

🔍 **RECHERCHES :**
• "Cherche les dépenses de transport"
• "Montre-moi les dépenses contenant 'restaurant'"
• "Trouve toutes les dépenses de plus de 50000 FCFA"

📈 **ANALYSES DE TENDANCES :**
• "Analyse des tendances"
• "Évolution de mes dépenses"
• "Progression mensuelle"

💰 **ANALYSES BUDGÉTAIRES :**
• "Analyse de mon budget"
• "Estimation mensuelle"
• "Recommandations budgétaires"

📝 **DÉTAILS ET HISTORIQUE :**
• "Montre-moi mes dépenses récentes"
• "Détail des dépenses d'aujourd'hui"
• "Historique complet"

💡 **CONSEILS D'UTILISATION :**
• Posez vos questions naturellement
• Utilisez des mots-clés spécifiques
• Demandez des comparaisons
• Explorez les tendances

🎯 **EXEMPLES AVANCÉS :**
• "Compare mes dépenses de cette semaine avec la semaine dernière"
• "Quelle catégorie me coûte le plus cher ce mois ?"
• "Montre-moi l'évolution de mes dépenses sur 6 mois"
• "Analyse complète de mes dépenses de transport"

❓ **Besoin d'aide ?** Posez votre question et je vous guiderai !"""
