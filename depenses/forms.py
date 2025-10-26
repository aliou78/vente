from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Depense, Categorie


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    
    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        if commit:
            user.save()
        return user


class DepenseForm(forms.ModelForm):
    nouvelle_categorie = forms.CharField(
        max_length=100, 
        required=False, 
        label="Ou créer une nouvelle catégorie",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la nouvelle catégorie'})
    )
    
    class Meta:
        model = Depense
        fields = ['categorie', 'montant', 'description', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'montant': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01', 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['categorie'].widget.attrs.update({'class': 'form-control'})
        self.fields['categorie'].required = False  # Rendre le champ catégorie optionnel
    
    def clean(self):
        cleaned_data = super().clean()
        categorie = cleaned_data.get('categorie')
        nouvelle_categorie = cleaned_data.get('nouvelle_categorie')
        
        # Si aucune catégorie existante n'est sélectionnée et qu'aucune nouvelle catégorie n'est saisie
        if not categorie and not nouvelle_categorie:
            raise forms.ValidationError("Veuillez sélectionner une catégorie existante ou créer une nouvelle catégorie.")
        
        # Si les deux sont remplis
        if categorie and nouvelle_categorie:
            raise forms.ValidationError("Veuillez choisir soit une catégorie existante, soit créer une nouvelle catégorie, mais pas les deux.")
        
        return cleaned_data
    
    def save(self, commit=True):
        depense = super().save(commit=False)
        
        # Si une nouvelle catégorie est saisie, la créer
        if self.cleaned_data.get('nouvelle_categorie'):
            categorie, created = Categorie.objects.get_or_create(
                nom=self.cleaned_data['nouvelle_categorie'].strip()
            )
            depense.categorie = categorie
        
        if commit:
            depense.save()
        
        return depense


class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la catégorie'})
        }
