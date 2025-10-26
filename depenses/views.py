from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Q
from django.http import JsonResponse, HttpResponse
from django.core.paginator import Paginator
from datetime import datetime, timedelta
from decimal import Decimal
import csv
import json

from .models import Depense, Categorie
from .forms import CustomUserCreationForm, DepenseForm, CategorieForm
from .professional_chatbot import ProfessionalChatbot


def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Compte créé avec succès !')
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'depenses/register.html', {'form': form})


def accueil_view(request):
    """Page d'accueil pour les utilisateurs non connectés"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'depenses/accueil.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        from django.contrib.auth import authenticate
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Bienvenue {user.first_name} !')
            return redirect('dashboard')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    return render(request, 'depenses/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('login')


@login_required
def dashboard(request):
    # Statistiques du mois actuel
    now = datetime.now()
    start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    end_of_month = (start_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
    
    # Dépenses du mois actuel
    depenses_mois_actuel = Depense.objects.filter(
        utilisateur=request.user,
        date__range=[start_of_month.date(), end_of_month.date()]
    )
    
    total_mois_actuel = depenses_mois_actuel.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
    
    # Dépenses du mois précédent
    if start_of_month.month == 1:
        start_of_previous_month = start_of_month.replace(year=start_of_month.year-1, month=12)
    else:
        start_of_previous_month = start_of_month.replace(month=start_of_month.month-1)
    
    end_of_previous_month = start_of_month - timedelta(days=1)
    
    depenses_mois_precedent = Depense.objects.filter(
        utilisateur=request.user,
        date__range=[start_of_previous_month.date(), end_of_previous_month.date()]
    )
    
    total_mois_precedent = depenses_mois_precedent.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
    
    # Comparaison avec le mois précédent
    if total_mois_precedent > 0:
        evolution = ((total_mois_actuel - total_mois_precedent) / total_mois_precedent) * 100
    else:
        evolution = 0
    
    # Dépenses par catégorie pour le graphique
    depenses_par_categorie = depenses_mois_actuel.values('categorie__nom').annotate(
        total=Sum('montant')
    ).order_by('-total')
    
    # Dépenses récentes
    depenses_recentes = Depense.objects.filter(utilisateur=request.user).order_by('-date')[:5]
    
    context = {
        'total_mois_actuel': total_mois_actuel,
        'total_mois_precedent': total_mois_precedent,
        'evolution': evolution,
        'depenses_par_categorie': list(depenses_par_categorie),
        'depenses_recentes': depenses_recentes,
    }
    
    return render(request, 'depenses/dashboard.html', context)


@login_required
def liste_depenses(request):
    # Commencer avec toutes les dépenses de l'utilisateur
    depenses = Depense.objects.filter(utilisateur=request.user)
    
    # Filtrage par période
    periode = request.GET.get('periode', '')
    if periode == 'jour':
        today = datetime.now().date()
        depenses = depenses.filter(date=today)
    elif periode == 'semaine':
        today = datetime.now().date()
        # Calculer le début de la semaine (lundi)
        start_week = today - timedelta(days=today.weekday())
        # Calculer la fin de la semaine (dimanche)
        end_week = start_week + timedelta(days=6)
        depenses = depenses.filter(date__range=[start_week, end_week])
    elif periode == 'mois':
        now = datetime.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        end_of_month = (start_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        depenses = depenses.filter(date__range=[start_of_month.date(), end_of_month.date()])
    
    # Filtrage par catégorie
    categorie_id = request.GET.get('categorie', '')
    if categorie_id:
        depenses = depenses.filter(categorie_id=categorie_id)
    
    
    # Trier par date décroissante
    depenses = depenses.order_by('-date')
    
    # Calculer le total des dépenses filtrées AVANT la pagination
    total_depenses = depenses.aggregate(Sum('montant'))['montant__sum'] or Decimal('0')
    count_depenses = depenses.count()
    
    # Pagination
    paginator = Paginator(depenses, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Liste des catégories pour le filtre
    categories = Categorie.objects.all().order_by('nom')
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'periode': periode,
        'categorie_id': categorie_id,
        'total_depenses': total_depenses,
        'count_depenses': count_depenses,
    }
    
    return render(request, 'depenses/liste_depenses.html', context)


@login_required
def ajout_depense(request):
    if request.method == 'POST':
        form = DepenseForm(request.POST)
        if form.is_valid():
            depense = form.save(commit=False)
            depense.utilisateur = request.user
            depense.save()
            
            # Message de succès avec détails
            messages.success(request, f'Dépense de {depense.montant} FCFA ajoutée avec succès dans la catégorie "{depense.categorie.nom}" !')
            
            # Redirection intelligente
            if request.POST.get('continue', False):
                return redirect('ajout_depense')
            else:
                return redirect('liste_depenses')
    else:
        form = DepenseForm()
    
    return render(request, 'depenses/ajout_depense.html', {'form': form})


@login_required
def modifier_depense(request, depense_id):
    depense = get_object_or_404(Depense, id=depense_id, utilisateur=request.user)
    
    if request.method == 'POST':
        form = DepenseForm(request.POST, instance=depense)
        if form.is_valid():
            form.save()
            messages.success(request, 'Dépense modifiée avec succès !')
            return redirect('liste_depenses')
    else:
        form = DepenseForm(instance=depense)
    
    return render(request, 'depenses/modifier_depense.html', {'form': form, 'depense': depense})


@login_required
def supprimer_depense(request, depense_id):
    depense = get_object_or_404(Depense, id=depense_id, utilisateur=request.user)
    
    if request.method == 'POST':
        depense.delete()
        messages.success(request, 'Dépense supprimée avec succès !')
        return redirect('liste_depenses')
    
    return render(request, 'depenses/supprimer_depense.html', {'depense': depense})


@login_required
def categories(request):
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie ajoutée avec succès !')
            return redirect('categories')
    else:
        form = CategorieForm()
    
    categories = Categorie.objects.all().order_by('nom')
    
    return render(request, 'depenses/categories.html', {'form': form, 'categories': categories})


@login_required
def supprimer_categorie(request, categorie_id):
    categorie = get_object_or_404(Categorie, id=categorie_id)
    
    if request.method == 'POST':
        # Vérifier s'il y a des dépenses associées
        if Depense.objects.filter(categorie=categorie).exists():
            messages.error(request, 'Impossible de supprimer cette catégorie car elle contient des dépenses.')
        else:
            categorie.delete()
            messages.success(request, 'Catégorie supprimée avec succès !')
        return redirect('categories')
    
    return render(request, 'depenses/supprimer_categorie.html', {'categorie': categorie})


@login_required
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="depenses.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Date', 'Catégorie', 'Montant', 'Description'])
    
    depenses = Depense.objects.filter(utilisateur=request.user).order_by('-date')
    for depense in depenses:
        writer.writerow([
            depense.date.strftime('%d/%m/%Y'),
            depense.categorie.nom,
            str(depense.montant),
            depense.description
        ])
    
    return response


@login_required
def api_depenses_par_categorie(request):
    """API pour les données du graphique Chart.js"""
    now = datetime.now()
    start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    end_of_month = (start_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
    
    depenses_par_categorie = Depense.objects.filter(
        utilisateur=request.user,
        date__range=[start_of_month.date(), end_of_month.date()]
    ).values('categorie__nom').annotate(
        total=Sum('montant')
    ).order_by('-total')
    
    labels = [item['categorie__nom'] for item in depenses_par_categorie]
    data = [float(item['total']) for item in depenses_par_categorie]
    
    return JsonResponse({
        'labels': labels,
        'data': data
    })


@login_required
def chatbot_view(request):
    """Vue pour l'assistant intelligent"""
    response = None
    question = ""
    
    if request.method == 'POST':
        question = request.POST.get('question', '').strip()
        if question:
            # Créer l'instance de l'assistant
            assistant = ProfessionalChatbot(request.user)
            
            # Traiter la question
            response = assistant.process_question(question)
    
    context = {
        'question': question,
        'response': response,
    }
    
    return render(request, 'depenses/chatbot.html', context)


@login_required
def chatbot_api(request):
    """API pour le chatbot (AJAX)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            question = data.get('question', '').strip()
            
            if not question:
                return JsonResponse({
                    'success': False,
                    'error': 'Question vide'
                })
            
            # Validation de la longueur de la question
            if len(question) > 500:
                return JsonResponse({
                    'success': False,
                    'error': 'Question trop longue (max 500 caractères)'
                })
            
            # Créer l'instance de l'assistant
            assistant = ProfessionalChatbot(request.user)
            
            # Traiter la question
            try:
                response = assistant.process_question(question)
                
                return JsonResponse({
                    'success': True,
                    'response': response,
                    'question': question
                })
            except Exception as e:
                return JsonResponse({
                    'success': False,
                    'error': f'Erreur de traitement: {str(e)}'
                })
                
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'error': 'Format de données invalide'
            })
        except Exception as e:
            # Log l'erreur pour le debug
            import logging
            logger = logging.getLogger(__name__)
            logger.error(f"Erreur chatbot: {str(e)}")
            
            return JsonResponse({
                'success': False,
                'error': 'Erreur interne du serveur'
            })
    
    return JsonResponse({
        'success': False,
        'error': 'Méthode non autorisée'
    })
