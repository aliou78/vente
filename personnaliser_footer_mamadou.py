#!/usr/bin/env python
"""
Script de personnalisation du footer pour Mamadou Aliou Diallo
Étudiant en Informatique - Analyse des Performances Digitales
"""

def personnaliser_footer():
    """Personnalise le footer avec les informations de Mamadou"""
    
    print("🎨 Personnalisation du Footer pour Mamadou Aliou Diallo")
    print("=" * 60)
    
    # Informations de Mamadou
    nom = "Mamadou Aliou Diallo"
    titre = "Étudiant en Informatique - Analyse des Performances Digitales"
    description = "Étudiant passionné par l'analyse des performances digitales et le développement d'applications web intelligentes."
    
    print(f"👤 Nom : {nom}")
    print(f"🎓 Titre : {titre}")
    print(f"📝 Description : {description}")
    
    # Demander les liens sociaux
    print("\n🔗 Veuillez entrer vos liens sociaux :")
    github = input("Votre URL GitHub (ex: https://github.com/mamadou-aliou-diallo) : ").strip()
    linkedin = input("Votre URL LinkedIn (ex: https://linkedin.com/in/mamadou-aliou-diallo) : ").strip()
    email = input("Votre email : ").strip()
    
    # Valeurs par défaut si vides
    if not github:
        github = "https://github.com/mamadou-aliou-diallo"
    if not linkedin:
        linkedin = "https://linkedin.com/in/mamadou-aliou-diallo"
    if not email:
        email = "ma.diallo5@isepat.edu.sn"
    
    # Mettre à jour le fichier footer.html
    footer_path = "templates/partials/footer.html"
    
    try:
        with open(footer_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remplacer les informations
        content = content.replace("Votre Nom", nom)
        content = content.replace("Développeur Full-Stack", titre)
        content = content.replace("Passionné par le développement d'applications web modernes et l'intelligence artificielle.", description)
        content = content.replace("https://github.com/votre-username", github)
        content = content.replace("https://linkedin.com/in/votre-profile", linkedin)
        content = content.replace("votre-email@example.com", email)
        
        # Sauvegarder
        with open(footer_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\n✅ Footer personnalisé avec succès !")
        print(f"👤 Nom : {nom}")
        print(f"🎓 Titre : {titre}")
        print(f"🔗 GitHub : {github}")
        print(f"🔗 LinkedIn : {linkedin}")
        print(f"📧 Email : {email}")
        
        print(f"\n🎯 Technologies ajoutées :")
        print(f"   • Django, Python, Bootstrap, JavaScript, SQLite")
        print(f"   • Analytics, Performance (spécialisé pour votre domaine)")
        
    except FileNotFoundError:
        print(f"❌ Erreur : Fichier {footer_path} non trouvé")
    except Exception as e:
        print(f"❌ Erreur : {e}")

def afficher_footer_actuel():
    """Affiche le footer actuel"""
    print("📋 Footer actuel :")
    print("=" * 40)
    
    try:
        with open("templates/partials/footer.html", 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extraire les informations
        import re
        
        name_match = re.search(r'<h6 class="mb-1">([^<]+)</h6>', content)
        title_match = re.search(r'<small class="text-muted">([^<]+)</small>', content)
        
        if name_match:
            print(f"👤 Nom : {name_match.group(1)}")
        if title_match:
            print(f"🎓 Titre : {title_match.group(1)}")
            
    except FileNotFoundError:
        print("❌ Fichier footer non trouvé")
    except Exception as e:
        print(f"❌ Erreur : {e}")

if __name__ == "__main__":
    print("🎨 Personnalisation du Footer - Mamadou Aliou Diallo")
    print("=" * 60)
    print("1. Personnaliser avec vos informations")
    print("2. Afficher le footer actuel")
    print("3. Quitter")
    
    choice = input("\nChoisissez une option (1-3) : ").strip()
    
    if choice == "1":
        personnaliser_footer()
    elif choice == "2":
        afficher_footer_actuel()
    elif choice == "3":
        print("👋 Au revoir Mamadou !")
    else:
        print("❌ Option invalide")
