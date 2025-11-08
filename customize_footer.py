#!/usr/bin/env python
"""
Script pour personnaliser le footer avec vos informations
Exécutez ce script pour mettre à jour automatiquement vos informations
"""

import os
import re

def update_footer_info():
    """Met à jour le footer avec vos informations personnelles"""
    
    print("🎨 Personnalisation du Footer MonBudget")
    print("=" * 50)
    
    # Collecter les informations
    print("\n📝 Veuillez entrer vos informations :")
    
    name = input("Votre nom complet : ").strip()
    title = input("Votre titre professionnel (ex: Développeur Full-Stack) : ").strip()
    description = input("Description courte (optionnel) : ").strip()
    github = input("Votre URL GitHub (ex: https://github.com/username) : ").strip()
    linkedin = input("Votre URL LinkedIn (ex: https://linkedin.com/in/username) : ").strip()
    email = input("Votre email : ").strip()
    
    # Valeurs par défaut si vides
    if not title:
        title = "Développeur Full-Stack"
    if not description:
        description = "Passionné par le développement d'applications web modernes et l'intelligence artificielle."
    
    # Mettre à jour le fichier footer.html
    footer_path = "templates/partials/footer.html"
    
    try:
        with open(footer_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remplacer les informations
        content = content.replace("Votre Nom", name)
        content = content.replace("Développeur Full-Stack", title)
        content = content.replace("Passionné par le développement d'applications web modernes et l'intelligence artificielle.", description)
        content = content.replace("https://github.com/votre-username", github)
        content = content.replace("https://linkedin.com/in/votre-profile", linkedin)
        content = content.replace("votre-email@example.com", email)
        
        # Sauvegarder
        with open(footer_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\n✅ Footer mis à jour avec succès !")
        print(f"👤 Nom : {name}")
        print(f"💼 Titre : {title}")
        print(f"🔗 GitHub : {github}")
        print(f"🔗 LinkedIn : {linkedin}")
        print(f"📧 Email : {email}")
        
    except FileNotFoundError:
        print(f"❌ Erreur : Fichier {footer_path} non trouvé")
    except Exception as e:
        print(f"❌ Erreur : {e}")

def show_current_info():
    """Affiche les informations actuelles"""
    print("📋 Informations actuelles du footer :")
    print("=" * 40)
    
    try:
        with open("templates/partials/footer.html", 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extraire les informations
        import re
        
        name_match = re.search(r'<h6 class="mb-1">([^<]+)</h6>', content)
        title_match = re.search(r'<small class="text-muted">([^<]+)</small>', content)
        github_match = re.search(r'href="([^"]*github[^"]*)"', content)
        linkedin_match = re.search(r'href="([^"]*linkedin[^"]*)"', content)
        email_match = re.search(r'href="mailto:([^"]*)"', content)
        
        if name_match:
            print(f"👤 Nom : {name_match.group(1)}")
        if title_match:
            print(f"💼 Titre : {title_match.group(1)}")
        if github_match:
            print(f"🔗 GitHub : {github_match.group(1)}")
        if linkedin_match:
            print(f"🔗 LinkedIn : {linkedin_match.group(1)}")
        if email_match:
            print(f"📧 Email : {email_match.group(1)}")
            
    except FileNotFoundError:
        print("❌ Fichier footer non trouvé")
    except Exception as e:
        print(f"❌ Erreur : {e}")

if __name__ == "__main__":
    print("🎨 Personnalisation du Footer MonBudget")
    print("=" * 50)
    print("1. Mettre à jour les informations")
    print("2. Afficher les informations actuelles")
    print("3. Quitter")
    
    choice = input("\nChoisissez une option (1-3) : ").strip()
    
    if choice == "1":
        update_footer_info()
    elif choice == "2":
        show_current_info()
    elif choice == "3":
        print("👋 Au revoir !")
    else:
        print("❌ Option invalide")




