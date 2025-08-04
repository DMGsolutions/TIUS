#!/usr/bin/env python3
"""
Script de débogage pour capturer l'erreur complète
"""

import tkinter as tk
from tkinter import messagebox
import os
import sys
import traceback

# Ajouter le répertoire courant au path pour les imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    """Point d'entrée principal avec débogage détaillé"""
    try:
        print("Démarrage du débogage...")
        print("1. Import de BudgetManagerApp...")
        from ui.main_window import BudgetManagerApp
        print("✓ Import OK")
        
        print("2. Création de l'application...")
        app = BudgetManagerApp()
        print("✓ Application créée")
        
        print("3. Lancement de l'application...")
        app.run()
        
    except Exception as e:
        print(f"✗ ERREUR: {str(e)}")
        print("Stack trace complète:")
        traceback.print_exc()
        # Aussi afficher dans une messagebox pour debug
        messagebox.showerror("Erreur Détaillée", f"Erreur: {str(e)}\n\nVoir la console pour la stack trace complète")

if __name__ == "__main__":
    main()
