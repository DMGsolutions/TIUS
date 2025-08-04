#!/usr/bin/env python3
"""
🚀 LANCEMENT RAPIDE DU GESTIONNAIRE DE BUDGET

Ce script lance directement l'application avec gestion d'erreurs.
Utilisez-le si vous voulez un démarrage simple et rapide.
"""

import sys
import os
import subprocess
from pathlib import Path

def main():
    print("=" * 60)
    print("   🚀 GESTIONNAIRE DE BUDGET - LANCEMENT RAPIDE")
    print("=" * 60)
    print()
    
    # Vérifier si nous sommes dans le bon répertoire
    current_dir = Path.cwd()
    main_file = current_dir / "main.py"
    
    if not main_file.exists():
        print("❌ Erreur: fichier main.py non trouvé")
        print("💡 Assurez-vous d'être dans le répertoire budget_manager")
        print(f"📁 Répertoire actuel: {current_dir}")
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Vérifier l'environnement virtuel
    venv_python = current_dir / ".venv" / "Scripts" / "python.exe"
    
    if venv_python.exists():
        print("✅ Environnement virtuel détecté")
        python_cmd = str(venv_python)
    else:
        print("⚠️ Pas d'environnement virtuel, utilisation de Python système")
        python_cmd = "python"
    
    print(f"🐍 Utilisation de: {python_cmd}")
    print()
    
    # Vérifier les dépendances
    try:
        print("🔍 Vérification des dépendances...")
        result = subprocess.run([python_cmd, "-c", "import pandas, matplotlib, openpyxl; print('Dépendances OK')"], 
                              capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("✅ Toutes les dépendances sont installées")
        else:
            print("❌ Dépendances manquantes")
            print("💡 Exécutez: pip install -r requirements.txt")
            print("   Ou lancez install.bat")
            input("\nAppuyez sur Entrée pour continuer quand même...")
    
    except Exception as e:
        print(f"⚠️ Impossible de vérifier les dépendances: {e}")
        print("💡 Continuons quand même...")
    
    print()
    print("🚀 Lancement de l'application...")
    print("💡 Fermez la fenêtre de l'application pour revenir ici")
    print()
    
    # Lancer l'application
    try:
        subprocess.run([python_cmd, "main.py"], check=True)
        print()
        print("✅ Application fermée normalement")
        
    except subprocess.CalledProcessError as e:
        print()
        print(f"❌ Erreur lors du lancement: {e}")
        print("💡 Vérifiez que toutes les dépendances sont installées")
        
    except KeyboardInterrupt:
        print()
        print("⚠️ Interruption par l'utilisateur")
        
    except Exception as e:
        print()
        print(f"❌ Erreur inattendue: {e}")
    
    print()
    print("👋 Merci d'avoir utilisé le gestionnaire de budget !")
    input("Appuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()
