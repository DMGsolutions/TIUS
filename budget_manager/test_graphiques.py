#!/usr/bin/env python3
"""
Script de test pour vérifier le bon fonctionnement des graphiques
"""

import sys
import os
import traceback
from datetime import datetime, timedelta

# Ajouter le répertoire courant au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db_manager import DatabaseManager

def test_graphiques():
    """Test du bon fonctionnement des graphiques avec des données"""
    try:
        print("=== Test des Graphiques ===")
        
        # Initialiser la base de données
        print("1. Initialisation de la base de données...")
        db = DatabaseManager()
        
        # Ajouter quelques transactions de test
        print("2. Ajout de données de test...")
        
        # Date actuelle
        today = datetime.now().strftime('%Y-%m-%d')
        yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
        
        # Récupérer les catégories existantes
        categories = db.get_categories()
        
        # Créer un dictionnaire nom -> id pour faciliter l'usage
        cat_by_name = {cat['name']: cat['id'] for cat in categories}
        cat_by_type = {cat['name']: cat['type'] for cat in categories}
        
        print(f"   Catégories disponibles: {list(cat_by_name.keys())}")
        
        # Ajouter quelques revenus (utiliser les catégories existantes)
        emploi_id = None
        alimentation_id = None
        transport_id = None
        loisirs_id = None
        
        for cat in categories:
            if cat['type'] == 'income' and emploi_id is None:
                emploi_id = cat['id']
            elif cat['type'] == 'expense':
                if 'alimentation' in cat['name'].lower() or 'nourriture' in cat['name'].lower():
                    alimentation_id = cat['id']
                elif 'transport' in cat['name'].lower():
                    transport_id = cat['id']
                elif 'loisir' in cat['name'].lower() or 'divertissement' in cat['name'].lower():
                    loisirs_id = cat['id']
        
        # Utiliser la première catégorie disponible si pas trouvé
        if emploi_id is None:
            emploi_id = [cat['id'] for cat in categories if cat['type'] == 'income'][0] if any(cat['type'] == 'income' for cat in categories) else 1
        
        if alimentation_id is None:
            alimentation_id = [cat['id'] for cat in categories if cat['type'] == 'expense'][0] if any(cat['type'] == 'expense' for cat in categories) else 2
        
        if transport_id is None:
            transport_id = [cat['id'] for cat in categories if cat['type'] == 'expense'][1] if len([cat for cat in categories if cat['type'] == 'expense']) > 1 else alimentation_id
        
        if loisirs_id is None:
            loisirs_id = [cat['id'] for cat in categories if cat['type'] == 'expense'][2] if len([cat for cat in categories if cat['type'] == 'expense']) > 2 else alimentation_id
        
        # Ajouter quelques revenus
        db.add_transaction(500.0, "Salaire", emploi_id, today)
        db.add_transaction(100.0, "Freelance", emploi_id, yesterday)
        
        # Ajouter quelques dépenses
        db.add_transaction(200.0, "Courses", alimentation_id, today)
        db.add_transaction(50.0, "Essence", transport_id, yesterday)
        db.add_transaction(30.0, "Cinéma", loisirs_id, today)
        
        print("✓ Données de test ajoutées")
        
        # Tester la récupération des résumés par catégorie
        print("3. Test du résumé par catégorie...")
        category_summary = db.get_category_summary()
        
        print(f"   Nombre de catégories: {len(category_summary)}")
        
        for cat in category_summary:
            total = cat.get('total', 0)
            print(f"   - {cat['name']} ({cat['type']}): {total}€")
        
        # Tester les filtres pour les graphiques (comme dans charts.py)
        print("4. Test des filtres pour graphiques...")
        
        incomes = [cat for cat in category_summary if cat['type'] == 'income' and cat.get('total', 0) and cat.get('total', 0) > 0]
        expenses = [cat for cat in category_summary if cat['type'] == 'expense' and cat.get('total', 0) and cat.get('total', 0) > 0]
        
        print(f"   Revenus filtrés: {len(incomes)}")
        for inc in incomes:
            print(f"     - {inc['name']}: {inc.get('total', 0)}€")
        
        print(f"   Dépenses filtrées: {len(expenses)}")
        for exp in expenses:
            print(f"     - {exp['name']}: {exp.get('total', 0)}€")
        
        print("✅ Test terminé avec succès!")
        print("\nVous pouvez maintenant lancer l'application et tester les graphiques.")
        print("Les données de test ont été ajoutées à la base de données.")
        
        # DatabaseManager utilise des connexions automatiques, pas besoin de close()
        
    except Exception as e:
        print(f"❌ Erreur lors du test: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    test_graphiques()
