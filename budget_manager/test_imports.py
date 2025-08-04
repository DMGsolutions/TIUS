#!/usr/bin/env python3
"""Test d'import progressif pour isoler le problème"""

import sys
import traceback

print("1. Test import base...")
try:
    import tkinter as tk
    from tkinter import ttk
    print("✓ tkinter imports OK")
except Exception as e:
    print(f"✗ tkinter import error: {e}")
    exit(1)

print("2. Test import database...")
try:
    from database.db_manager import DatabaseManager
    print("✓ database import OK")
except Exception as e:
    print(f"✗ database import error: {e}")
    traceback.print_exc()

print("3. Test import modern_style...")
try:
    from ui.modern_style import ModernStyle
    print("✓ modern_style import OK")
except Exception as e:
    print(f"✗ modern_style import error: {e}")
    traceback.print_exc()

print("4. Test application simple...")
try:
    root = tk.Tk()
    root.title("Test Application")
    
    # Appliquer le style moderne
    style = ModernStyle(root)
    style.apply()
    
    # Label simple
    label = ttk.Label(root, text="Test Label")
    label.pack()
    
    print("✓ Style appliqué OK")
    root.destroy()
except Exception as e:
    print(f"✗ Style application error: {e}")
    traceback.print_exc()

print("5. Test import main_window...")
try:
    from ui.main_window import BudgetManagerApp
    print("✓ main_window import OK")
except Exception as e:
    print(f"✗ main_window import error: {e}")
    traceback.print_exc()

print("Tests terminés.")
