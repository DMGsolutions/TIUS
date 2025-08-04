#!/usr/bin/env python3
"""Test de création de l'application principale"""

import sys
import traceback
import tkinter as tk
from tkinter import ttk

print("Test de création de l'application...")

try:
    # Import progressif
    from ui.main_window import BudgetManagerApp
    print("✓ Import OK")
    
    # Création de l'application
    app = BudgetManagerApp()
    print("✓ Application créée OK")
    
    # Ne pas lancer mainloop, juste tester la création
    app.root.destroy()
    print("✓ Test terminé avec succès")
    
except Exception as e:
    print(f"✗ Erreur lors de la création: {e}")
    traceback.print_exc()
