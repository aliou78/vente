"""
Assistant IA simplifié pour MonBudget
Version stable sans dépendances complexes
"""
from datetime import datetime, timedelta, date
from decimal import Decimal
from django.db.models import Sum, Count
from .models import Depense, Categorie


class SimpleChatbot:
    def __init__(self, user):
        self.user = user
        self.depenses = Depense.objects.filter(utilisateur=user)
    
    def process_question(self, question):
        """
        Traite la question de l'utilisateur et retourne une réponse
        """
        try:
            question_lower = question.lower()
            
            # Détection des mots-clés et traitement
            if any(word in question_lower for word in ['semaine', 'cette semaine', 'semaine actuelle']):
                return self._get_weekly_summary()
            elif any(word in question_lower for word in ['mois', 'ce mois', 'mois actuel']):
                return self._get_monthly_summary()
            elif any(word in question_lower for word in ['aujourd\'hui', 'aujourd hui', 'ce jour']):
                return self._get_daily_summary()
            elif any(word in question_lower for word in ['catégorie', 'catégories', 'plus grande', 'principale']):
                return self._get_category_analysis()
            elif any(word in question_lower for word in ['moyenne', 'moyen', 'moyen par jour']):
                return self._get_average_analysis()
            elif any(word in question_lower for word in ['total', 'somme', 'combien', 'montant total']):
                return self._get_total_analysis()
            elif any(word in question_lower for word in ['résumé', 'bilan', 'aperçu', 'synthèse']):
                return self._get_general_summary()
            elif any(word in question_lower for word in ['dernière', 'récente', 'récentes']):
                return self._get_recent_expenses()
            else:
                return self._get_help_message()
                
        except Exception as e:
            return f"Erreur lors du traitement: {str(e)}"
    
    def _get_weekly_summary(self):
        """Résumé de la semaine actuelle"""
        try:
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
        except Exception as e:
            return f"Erreur lors de l'analyse de la semaine: {str(e)}"
    
    def _get_monthly_summary(self):
        """Résumé du mois actuel"""
        try:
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
        except Exception as e:
            return f"Erreur lors de l'analyse du mois: {str(e)}"
    
    def _get_daily_summary(self):
        """Résumé d'aujourd'hui"""
        try:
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
        except Exception as e:
            return f"Erreur lors de l'analyse du jour: {str(e)}"
    
    def _get_category_analysis(self):
        """Analyse des catégories"""
        try:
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
        except Exception as e:
            return f"Erreur lors de l'analyse des catégories: {str(e)}"
    
    def _get_average_analysis(self):
        """Analyse des moyennes"""
        try:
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
        except Exception as e:
            return f"Erreur lors de l'analyse des moyennes: {str(e)}"
    
    def _get_total_analysis(self):
        """Analyse du total général"""
        try:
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
        except Exception as e:
            return f"Erreur lors de l'analyse du total: {str(e)}"
    
    def _get_general_summary(self):
        """Résumé général"""
        try:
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
        except Exception as e:
            return f"Erreur lors du résumé général: {str(e)}"
    
    def _get_recent_expenses(self):
        """Dépenses récentes"""
        try:
            recent = self.depenses.order_by('-date')[:5]
            
            if not recent:
                return "📝 **Dépenses récentes**\n\nAucune dépense enregistrée."
            
            response = f"📝 **Dépenses récentes**\n\n"
            for dep in recent:
                response += f"• {dep.date.strftime('%d/%m/%Y')} - {dep.categorie.nom} : {dep.montant:,.0f} FCFA\n"
            
            return response
        except Exception as e:
            return f"Erreur lors de l'analyse des dépenses récentes: {str(e)}"
    
    def _get_help_message(self):
        """Message d'aide"""
        return """🤖 **Assistant MonBudget** - Comment puis-je vous aider ?

Voici les questions que vous pouvez me poser :

📅 **Périodes :**
• "Combien ai-je dépensé cette semaine ?"
• "Donne-moi le résumé du mois"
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




