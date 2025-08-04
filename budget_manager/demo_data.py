"""
Script de démonstration pour peupler la base de données avec des données d'exemple
"""

import sys
import os
from datetime import datetime, timedelta
import random

# Ajouter le répertoire parent au path pour les imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.db_manager import DatabaseManager

def populate_demo_data():
    """Peuple la base de données avec des données de démonstration"""
    print("🚀 Génération de données de démonstration...")
    
    # Initialiser la base de données
    db = DatabaseManager("budget_data.db")
    
    # Récupérer les catégories
    categories = db.get_categories()
    income_cats = [cat for cat in categories if cat['type'] == 'income']
    expense_cats = [cat for cat in categories if cat['type'] == 'expense']
    
    print(f"📊 Catégories disponibles: {len(income_cats)} revenus, {len(expense_cats)} dépenses")
    
    # Générer des transactions pour les 3 derniers mois
    start_date = datetime.now() - timedelta(days=90)
    current_date = start_date
    end_date = datetime.now()
    
    transactions_added = 0
    
    while current_date <= end_date:
        # Revenus (environ 1-2 fois par mois)
        if current_date.day in [1, 15] and income_cats:
            for income_cat in income_cats[:2]:  # Prendre les 2 premières catégories de revenus
                amount = random.uniform(1500, 3000)
                description = f"Revenu {income_cat['name']} - {current_date.strftime('%B %Y')}"
                
                db.add_transaction(
                    amount=amount,
                    description=description,
                    category_id=income_cat['id'],
                    transaction_date=current_date.strftime('%Y-%m-%d')
                )
                transactions_added += 1
        
        # Dépenses (environ 3-5 par semaine)
        if random.random() < 0.6 and expense_cats:  # 60% de chance d'avoir une dépense
            # Choisir une catégorie de dépense aléatoire
            expense_cat = random.choice(expense_cats)
            
            # Montants typiques selon la catégorie
            amount_ranges = {
                'alimentation': (10, 150),
                'transport': (5, 80),
                'logement': (500, 1200),
                'loisirs': (15, 200),
                'santé': (20, 300),
                'éducation': (50, 500),
                'autres': (5, 100)
            }
            
            # Déterminer le montant selon la catégorie
            cat_name_lower = expense_cat['name'].lower()
            amount_range = (20, 200)  # Par défaut
            
            for key, value in amount_ranges.items():
                if key in cat_name_lower:
                    amount_range = value
                    break
            
            amount = random.uniform(amount_range[0], amount_range[1])
            
            # Descriptions variées
            descriptions = [
                f"Achat {expense_cat['name']}",
                f"Dépense {expense_cat['name']}",
                f"Frais de {expense_cat['name']}",
                f"Paiement {expense_cat['name']}",
                f"Facture {expense_cat['name']}"
            ]
            
            description = random.choice(descriptions)
            
            db.add_transaction(
                amount=amount,
                description=description,
                category_id=expense_cat['id'],
                transaction_date=current_date.strftime('%Y-%m-%d')
            )
            transactions_added += 1
        
        # Passer au jour suivant
        current_date += timedelta(days=1)
    
    print(f"✅ {transactions_added} transactions de démonstration ajoutées")
    
    # Afficher un résumé
    summary = db.get_summary()
    print(f"💰 Résumé global:")
    print(f"   Revenus: {summary['income']:.2f} €")
    print(f"   Dépenses: {summary['expense']:.2f} €")
    print(f"   Solde: {summary['balance']:.2f} €")
    
    return True

def clear_demo_data():
    """Efface toutes les transactions (garde les catégories)"""
    print("🗑️ Suppression des données de démonstration...")
    
    db = DatabaseManager("budget_data.db")
    
    # Récupérer toutes les transactions
    transactions = db.get_transactions()
    
    # Supprimer chaque transaction
    deleted_count = 0
    for trans in transactions:
        if db.delete_transaction(trans['id']):
            deleted_count += 1
    
    print(f"✅ {deleted_count} transactions supprimées")
    return True

def main():
    """Menu principal"""
    print("=" * 60)
    print("   GESTIONNAIRE DE BUDGET - DONNÉES DE DÉMONSTRATION")
    print("=" * 60)
    print()
    
    while True:
        print("Que voulez-vous faire ?")
        print("1. 📊 Générer des données de démonstration")
        print("2. 🗑️ Effacer toutes les transactions")
        print("3. 📈 Afficher le résumé actuel")
        print("4. 🚪 Quitter")
        print()
        
        choice = input("Votre choix (1-4): ").strip()
        
        if choice == "1":
            print()
            if populate_demo_data():
                print("🎉 Données de démonstration générées avec succès !")
                print("💡 Vous pouvez maintenant lancer l'application avec: python main.py")
            print()
        
        elif choice == "2":
            print()
            confirm = input("⚠️ Êtes-vous sûr de vouloir effacer toutes les transactions ? (oui/non): ").lower()
            if confirm in ['oui', 'o', 'yes', 'y']:
                clear_demo_data()
                print("✅ Toutes les transactions ont été supprimées")
            else:
                print("❌ Suppression annulée")
            print()
        
        elif choice == "3":
            print()
            try:
                db = DatabaseManager("budget_data.db")
                summary = db.get_summary()
                transactions = db.get_transactions()
                
                print("📊 RÉSUMÉ ACTUEL")
                print("-" * 30)
                print(f"Nombre de transactions: {len(transactions)}")
                print(f"Total revenus: {summary['income']:.2f} €")
                print(f"Total dépenses: {summary['expense']:.2f} €")
                print(f"Solde: {summary['balance']:.2f} €")
                
                if transactions:
                    latest = max(transactions, key=lambda x: x['transaction_date'])
                    oldest = min(transactions, key=lambda x: x['transaction_date'])
                    print(f"Période: du {oldest['transaction_date']} au {latest['transaction_date']}")
            except Exception as e:
                print(f"❌ Erreur: {e}")
            print()
        
        elif choice == "4":
            print("👋 Au revoir !")
            break
        
        else:
            print("❌ Choix invalide, veuillez réessayer")
            print()

if __name__ == "__main__":
    main()
