#!/usr/bin/env python3
"""
Test minimal de l'application pour diagnostiquer les erreurs
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Ajouter le répertoire courant au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_database():
    """Test de la base de données"""
    try:
        from database.db_manager import DatabaseManager
        db = DatabaseManager("test_minimal.db")
        print("✅ Base de données OK")
        categories = db.get_categories()
        print(f"✅ {len(categories)} catégories chargées")
        
        # Nettoyer
        if os.path.exists("test_minimal.db"):
            try:
                os.remove("test_minimal.db")
            except:
                pass
        return True
    except Exception as e:
        print(f"❌ Erreur base de données: {e}")
        return False

def test_interface():
    """Test de l'interface basique"""
    try:
        root = tk.Tk()
        root.title("Test Interface")
        root.geometry("400x300")
        
        # Test des widgets de base
        frame = ttk.Frame(root)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        ttk.Label(frame, text="✅ Test Interface Réussi", font=("Arial", 14)).pack(pady=20)
        
        ttk.Button(frame, text="Fermer", command=root.destroy).pack(pady=10)
        
        # Centrer la fenêtre
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (200)
        y = (root.winfo_screenheight() // 2) - (150)
        root.geometry(f"400x300+{x}+{y}")
        
        print("✅ Interface tkinter OK")
        root.mainloop()
        return True
        
    except Exception as e:
        print(f"❌ Erreur interface: {e}")
        return False

def test_imports():
    """Test des imports critiques"""
    modules = {
        'tkinter': 'tk',
        'database.db_manager': 'DatabaseManager',
        'ui.modern_style': 'ModernStyle'
    }
    
    for module_name, class_name in modules.items():
        try:
            if module_name == 'tkinter':
                import tkinter as tk
                from tkinter import ttk
            else:
                module = __import__(module_name, fromlist=[class_name])
                getattr(module, class_name)
            print(f"✅ {module_name}")
        except Exception as e:
            print(f"❌ {module_name}: {e}")
            return False
    return True

def main():
    print("🔍 DIAGNOSTIC DE L'APPLICATION")
    print("=" * 40)
    
    print("\n1. Test des imports...")
    if not test_imports():
        print("❌ Échec imports")
        return
    
    print("\n2. Test de la base de données...")
    if not test_database():
        print("❌ Échec base de données")
        return
    
    print("\n3. Test de l'interface...")
    if not test_interface():
        print("❌ Échec interface")
        return
    
    print("\n✅ Tous les tests sont réussis !")
    print("💡 L'application devrait fonctionner normalement")

if __name__ == "__main__":
    main()
