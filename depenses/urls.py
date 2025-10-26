from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil_view, name='accueil'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('depenses/', views.liste_depenses, name='liste_depenses'),
    path('depenses/ajouter/', views.ajout_depense, name='ajout_depense'),
    path('depenses/<int:depense_id>/modifier/', views.modifier_depense, name='modifier_depense'),
    path('depenses/<int:depense_id>/supprimer/', views.supprimer_depense, name='supprimer_depense'),
    path('categories/', views.categories, name='categories'),
    path('categories/<int:categorie_id>/supprimer/', views.supprimer_categorie, name='supprimer_categorie'),
    path('export/csv/', views.export_csv, name='export_csv'),
    path('api/depenses-par-categorie/', views.api_depenses_par_categorie, name='api_depenses_par_categorie'),
    path('chatbot/', views.chatbot_view, name='chatbot'),
    path('api/chatbot/', views.chatbot_api, name='chatbot_api'),
]
