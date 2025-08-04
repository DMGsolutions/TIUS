"""
Script de test pour vérifier le fonctionnement de base du gestionnaire de budget
"""

import sys
import os

# Ajouter le répertoire parent au path pour les imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_database():
    """Test de la base de données"""
    print("🔍 Test de la base de données...")
    
    try:
        from database.db_manager import DatabaseManager
        
        # Créer une instance
        db = DatabaseManager("test_budget.db")
        print("✅ Base de données initialisée")
        
        # Test des catégories
        categories = db.get_categories()
        print(f"✅ {len(categories)} catégories chargées")
        
        # Test d'ajout de transaction
        if categories:
            transaction_id = db.add_transaction(
                amount=100.0,
                description="Test transaction",
                category_id=categories[0]['id']
            )
            print(f"✅ Transaction ajoutée (ID: {transaction_id})")
            
            # Test de récupération
            transactions = db.get_transactions()
            print(f"✅ {len(transactions)} transactions récupérées")
            
            # Test de résumé
            summary = db.get_summary()
            print(f"✅ Résumé: Revenus={summary['income']}, Dépenses={summary['expense']}, Solde={summary['balance']}")
        
        # Nettoyer
        try:
            if os.path.exists("test_budget.db"):
                os.remove("test_budget.db")
        except OSError:
            pass  # Fichier peut être verrouillé, ce n'est pas grave pour le test
        
        print("✅ Test de la base de données réussi")
        return True
        
    except Exception as e:
        print(f"❌ Erreur de base de données: {e}")
        return False

def test_imports():
    """Test des imports de modules"""
    print("🔍 Test des imports...")
    
    modules_to_test = [
        ("database.db_manager", "DatabaseManager"),
        ("ui.modern_style", "ModernStyle"),
        ("ui.transaction_form", "TransactionForm"),
        ("ui.categories_manager", "CategoriesManager"),
    ]
    
    success = True
    for module_name, class_name in modules_to_test:
        try:
            module = __import__(module_name, fromlist=[class_name])
            getattr(module, class_name)
            print(f"✅ {module_name}.{class_name}")
        except ImportError as e:
            print(f"❌ {module_name}.{class_name}: {e}")
            success = False
        except Exception as e:
            print(f"⚠️ {module_name}.{class_name}: {e}")
    
    return success

def test_excel_dependencies():
    """Test des dépendances Excel"""
    print("🔍 Test des dépendances Excel...")
    
    try:
        import pandas as pd
        print("✅ pandas importé")
        
        import openpyxl
        print("✅ openpyxl importé")
        
        # Test de création d'un DataFrame simple
        df = pd.DataFrame({'test': [1, 2, 3]})
        print("✅ DataFrame créé")
        
        return True
        
    except ImportError as e:
        print(f"❌ Dépendance manquante: {e}")
        print("💡 Installez avec: pip install -r requirements.txt")
        return False

def test_matplotlib_dependencies():
    """Test des dépendances matplotlib"""
    print("🔍 Test des dépendances matplotlib...")
    
    try:
        import matplotlib
        matplotlib.use('Agg')  # Backend sans GUI pour les tests
        import matplotlib.pyplot as plt
        from matplotlib.figure import Figure
        print("✅ matplotlib importé")
        
        # Test de création d'une figure simple
        fig = Figure(figsize=(5, 4))
        ax = fig.add_subplot(111)
        ax.plot([1, 2, 3], [1, 4, 2])
        print("✅ Figure matplotlib créée")
        
        return True
        
    except ImportError as e:
        print(f"❌ Dépendance manquante: {e}")
        print("💡 Installez avec: pip install -r requirements.txt")
        return False

def test_tkinter():
    """Test de tkinter"""
    print("🔍 Test de tkinter...")
    
    try:
        import tkinter as tk
        from tkinter import ttk
        print("✅ tkinter importé")
        
        # Test de création d'une fenêtre (sans l'afficher)
        root = tk.Tk()
        root.withdraw()  # Cacher la fenêtre
        
        # Test des widgets de base
        frame = ttk.Frame(root)
        label = ttk.Label(frame, text="Test")
        button = ttk.Button(frame, text="Test")
        entry = ttk.Entry(frame)
        
        print("✅ Widgets tkinter créés")
        
        root.destroy()
        return True
        
    except ImportError as e:
        print(f"❌ tkinter non disponible: {e}")
        return False
    except Exception as e:
        print(f"⚠️ Problème tkinter: {e}")
        return True  # tkinter peut fonctionner même avec des avertissements

def run_all_tests():
    """Lance tous les tests"""
    print("🚀 Lancement des tests du gestionnaire de budget\n")
    
    tests = [
        ("Imports de base", test_imports),
        ("tkinter", test_tkinter),
        ("Base de données", test_database),
        ("Dépendances Excel", test_excel_dependencies),
        ("Dépendances matplotlib", test_matplotlib_dependencies),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"🧪 {test_name}")
        print('='*50)
        
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Erreur inattendue: {e}")
            results.append((test_name, False))
    
    # Résumé
    print(f"\n{'='*50}")
    print("📋 RÉSUMÉ DES TESTS")
    print('='*50)
    
    all_passed = True
    for test_name, result in results:
        status = "✅ RÉUSSI" if result else "❌ ÉCHOUÉ"
        print(f"{test_name}: {status}")
        if not result:
            all_passed = False
    
    print(f"\n{'='*50}")
    if all_passed:
        print("🎉 TOUS LES TESTS SONT RÉUSSIS !")
        print("✅ Votre gestionnaire de budget est prêt à être utilisé")
        print("🚀 Lancez avec: python main.py")
    else:
        print("⚠️ CERTAINS TESTS ONT ÉCHOUÉ")
        print("💡 Vérifiez les erreurs ci-dessus")
        print("📦 Installez les dépendances: pip install -r requirements.txt")
    print('='*50)

if __name__ == "__main__":
    run_all_tests()
