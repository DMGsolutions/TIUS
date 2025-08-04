"""
Gestionnaire d'import/export Excel pour le gestionnaire de budget
"""

import pandas as pd
from datetime import datetime
from typing import List, Dict, Optional
import os
from database.db_manager import DatabaseManager

class ExcelManager:
    """Gestionnaire pour l'import et l'export de données Excel"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
    
    def export_to_excel(self, file_path: str, start_date: str = None, end_date: str = None) -> bool:
        """Exporte les données vers un fichier Excel"""
        try:
            # Récupérer les transactions
            transactions = self.db_manager.get_transactions(start_date, end_date)
            
            if not transactions:
                return False
            
            # Convertir en DataFrame
            df_transactions = pd.DataFrame(transactions)
            
            # Reformater les colonnes
            df_transactions['amount'] = df_transactions['amount'].astype(float)
            df_transactions['transaction_date'] = pd.to_datetime(df_transactions['transaction_date'])
            
            # Réorganiser les colonnes
            columns_order = ['id', 'transaction_date', 'description', 'category_name', 
                           'category_type', 'amount']
            df_transactions = df_transactions[columns_order]
            
            # Renommer les colonnes en français
            df_transactions.columns = ['ID', 'Date', 'Description', 'Catégorie', 
                                     'Type', 'Montant']
            
            # Récupérer le résumé
            summary = self.db_manager.get_summary(start_date, end_date)
            category_summary = self.db_manager.get_category_summary(start_date, end_date)
            
            # Créer le DataFrame de résumé
            summary_data = [
                ['Total Revenus', summary['income']],
                ['Total Dépenses', summary['expense']],
                ['Solde', summary['balance']]
            ]
            df_summary = pd.DataFrame(summary_data, columns=['Élément', 'Montant'])
            
            # Créer le DataFrame de résumé par catégorie
            df_category = pd.DataFrame(category_summary)
            if not df_category.empty:
                df_category = df_category[['name', 'type', 'total', 'transaction_count']]
                df_category.columns = ['Catégorie', 'Type', 'Total', 'Nb Transactions']
                df_category['Total'] = df_category['Total'].fillna(0)
            
            # Écrire vers Excel avec plusieurs feuilles
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                df_transactions.to_excel(writer, sheet_name='Transactions', index=False)
                df_summary.to_excel(writer, sheet_name='Résumé', index=False)
                if not df_category.empty:
                    df_category.to_excel(writer, sheet_name='Par Catégorie', index=False)
                
                # Ajouter des informations sur l'export
                export_info = pd.DataFrame([
                    ['Date d\'export', datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
                    ['Période début', start_date or 'Toutes'],
                    ['Période fin', end_date or 'Toutes'],
                    ['Nombre de transactions', len(transactions)]
                ], columns=['Information', 'Valeur'])
                
                export_info.to_excel(writer, sheet_name='Informations', index=False)
            
            return True
            
        except Exception as e:
            print(f"Erreur lors de l'export: {e}")
            return False
    
    def import_from_excel(self, file_path: str, sheet_name: str = None) -> Dict[str, int]:
        """Importe des données depuis un fichier Excel"""
        result = {'imported': 0, 'errors': 0, 'skipped': 0}
        
        try:
            # Lire le fichier Excel
            if sheet_name:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
            else:
                df = pd.read_excel(file_path)
            
            # Récupérer les catégories existantes
            categories = self.db_manager.get_categories()
            category_map = {cat['name'].lower(): cat['id'] for cat in categories}
            
            # Colonnes attendues (en français ou anglais)
            column_mapping = {
                'date': ['date', 'transaction_date', 'Date'],
                'description': ['description', 'Description', 'libelle', 'Libellé'],
                'amount': ['amount', 'montant', 'Montant'],
                'category': ['category', 'categorie', 'Catégorie', 'category_name']
            }
            
            # Identifier les colonnes
            found_columns = {}
            for key, possible_names in column_mapping.items():
                for col in df.columns:
                    if col in possible_names:
                        found_columns[key] = col
                        break
            
            if len(found_columns) < 3:  # Au minimum date, montant, description
                return {'error': 'Colonnes requises manquantes'}
            
            # Traiter chaque ligne
            for index, row in df.iterrows():
                try:
                    # Extraire les données
                    amount = float(row[found_columns['amount']])
                    description = str(row[found_columns['description']]) if 'description' in found_columns else f"Import ligne {index + 1}"
                    
                    # Traiter la date
                    if 'date' in found_columns:
                        date_val = row[found_columns['date']]
                        if pd.isna(date_val):
                            transaction_date = datetime.now().strftime('%Y-%m-%d')
                        else:
                            transaction_date = pd.to_datetime(date_val).strftime('%Y-%m-%d')
                    else:
                        transaction_date = datetime.now().strftime('%Y-%m-%d')
                    
                    # Traiter la catégorie
                    category_id = None
                    if 'category' in found_columns:
                        category_name = str(row[found_columns['category']]).lower()
                        category_id = category_map.get(category_name)
                    
                    # Si pas de catégorie trouvée, utiliser "Autres"
                    if not category_id:
                        category_id = category_map.get('autres', list(category_map.values())[0])
                    
                    # Ajouter la transaction
                    self.db_manager.add_transaction(
                        amount=amount,
                        description=description,
                        category_id=category_id,
                        transaction_date=transaction_date
                    )
                    
                    result['imported'] += 1
                    
                except Exception as e:
                    print(f"Erreur ligne {index + 1}: {e}")
                    result['errors'] += 1
            
            return result
            
        except Exception as e:
            return {'error': str(e)}
    
    def get_template_excel(self, file_path: str) -> bool:
        """Crée un fichier Excel template pour l'import"""
        try:
            # Données d'exemple
            template_data = [
                ['2024-01-01', 'Salaire Janvier', 'Salaire', 2500.00],
                ['2024-01-02', 'Courses Supermarché', 'Alimentation', -85.50],
                ['2024-01-03', 'Essence Voiture', 'Transport', -60.00],
                ['2024-01-05', 'Freelance Projet', 'Freelance', 500.00],
                ['2024-01-08', 'Restaurant', 'Loisirs', -45.00]
            ]
            
            df = pd.DataFrame(template_data, columns=['Date', 'Description', 'Catégorie', 'Montant'])
            
            # Récupérer les catégories disponibles
            categories = self.db_manager.get_categories()
            df_categories = pd.DataFrame(categories)
            df_categories = df_categories[['name', 'type']]
            df_categories.columns = ['Nom Catégorie', 'Type']
            
            # Instructions
            instructions = [
                ['Format des colonnes:', ''],
                ['Date', 'Format: YYYY-MM-DD (ex: 2024-01-01)'],
                ['Description', 'Texte libre décrivant la transaction'],
                ['Catégorie', 'Doit correspondre à une catégorie existante'],
                ['Montant', 'Nombre positif pour revenus, négatif pour dépenses'],
                ['', ''],
                ['Notes importantes:', ''],
                ['- Les montants négatifs sont des dépenses', ''],
                ['- Les montants positifs sont des revenus', ''],
                ['- Si la catégorie n\'existe pas, "Autres" sera utilisée', ''],
                ['- La date est obligatoire', '']
            ]
            
            df_instructions = pd.DataFrame(instructions, columns=['Instruction', 'Détail'])
            
            # Écrire vers Excel
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Exemple', index=False)
                df_categories.to_excel(writer, sheet_name='Catégories Disponibles', index=False)
                df_instructions.to_excel(writer, sheet_name='Instructions', index=False)
            
            return True
            
        except Exception as e:
            print(f"Erreur lors de la création du template: {e}")
            return False
