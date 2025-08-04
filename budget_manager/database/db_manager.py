"""
Gestionnaire de base de données pour le gestionnaire de budget
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple

class DatabaseManager:
    """Gestionnaire de base de données SQLite pour les données financières"""
    
    def __init__(self, db_path: str = "budget_data.db"):
        """Initialise la connexion à la base de données"""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Crée les tables nécessaires si elles n'existent pas"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Table des catégories
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS categories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
                    color TEXT DEFAULT '#3498db',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Table des transactions
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    amount REAL NOT NULL,
                    description TEXT,
                    category_id INTEGER,
                    transaction_date DATE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (category_id) REFERENCES categories (id)
                )
            ''')
            
            # Table des budgets
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS budgets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category_id INTEGER,
                    amount REAL NOT NULL,
                    period TEXT DEFAULT 'monthly',
                    start_date DATE NOT NULL,
                    end_date DATE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (category_id) REFERENCES categories (id)
                )
            ''')
            
            # Insérer des catégories par défaut
            default_categories = [
                ('Salary', 'income', '#27ae60'),
                ('Freelance', 'income', '#2ecc71'),
                ('Investments', 'income', '#16a085'),
                ('Food', 'expense', '#e74c3c'),
                ('Transportation', 'expense', '#f39c12'),
                ('Housing', 'expense', '#8e44ad'),
                ('Entertainment', 'expense', '#3498db'),
                ('Healthcare', 'expense', '#e67e22'),
                ('Education', 'expense', '#9b59b6'),
                ('Other', 'expense', '#95a5a6')
            ]
            
            cursor.executemany('''
                INSERT OR IGNORE INTO categories (name, type, color) 
                VALUES (?, ?, ?)
            ''', default_categories)
            
            conn.commit()
    
    def add_transaction(self, amount: float, description: str, category_id: int, 
                       transaction_date: str = None) -> int:
        """Ajoute une nouvelle transaction"""
        if transaction_date is None:
            transaction_date = datetime.now().strftime('%Y-%m-%d')
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO transactions (amount, description, category_id, transaction_date)
                VALUES (?, ?, ?, ?)
            ''', (amount, description, category_id, transaction_date))
            return cursor.lastrowid
    
    def get_transactions(self, start_date: str = None, end_date: str = None, 
                        category_id: int = None) -> List[Dict]:
        """Récupère les transactions avec filtres optionnels"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            query = '''
                SELECT t.id, t.amount, t.description, t.transaction_date,
                       c.name as category_name, c.type as category_type, c.color
                FROM transactions t
                LEFT JOIN categories c ON t.category_id = c.id
                WHERE 1=1
            '''
            params = []
            
            if start_date:
                query += ' AND t.transaction_date >= ?'
                params.append(start_date)
            
            if end_date:
                query += ' AND t.transaction_date <= ?'
                params.append(end_date)
            
            if category_id:
                query += ' AND t.category_id = ?'
                params.append(category_id)
            
            query += ' ORDER BY t.transaction_date DESC'
            
            cursor.execute(query, params)
            columns = [desc[0] for desc in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    def delete_transaction(self, transaction_id: int) -> bool:
        """Supprime une transaction"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM transactions WHERE id = ?', (transaction_id,))
            return cursor.rowcount > 0
    
    def update_transaction(self, transaction_id: int, amount: float = None, 
                          description: str = None, category_id: int = None,
                          transaction_date: str = None) -> bool:
        """Met à jour une transaction"""
        updates = []
        params = []
        
        if amount is not None:
            updates.append('amount = ?')
            params.append(amount)
        
        if description is not None:
            updates.append('description = ?')
            params.append(description)
        
        if category_id is not None:
            updates.append('category_id = ?')
            params.append(category_id)
        
        if transaction_date is not None:
            updates.append('transaction_date = ?')
            params.append(transaction_date)
        
        if not updates:
            return False
        
        params.append(transaction_id)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            query = f'UPDATE transactions SET {", ".join(updates)} WHERE id = ?'
            cursor.execute(query, params)
            return cursor.rowcount > 0
    
    def get_categories(self, category_type: str = None) -> List[Dict]:
        """Récupère les catégories"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            if category_type:
                cursor.execute('''
                    SELECT id, name, type, color FROM categories 
                    WHERE type = ? ORDER BY name
                ''', (category_type,))
            else:
                cursor.execute('''
                    SELECT id, name, type, color FROM categories 
                    ORDER BY type, name
                ''')
            
            columns = [desc[0] for desc in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    def add_category(self, name: str, category_type: str, color: str = '#3498db') -> int:
        """Ajoute une nouvelle catégorie"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO categories (name, type, color) VALUES (?, ?, ?)
            ''', (name, category_type, color))
            return cursor.lastrowid
    
    def delete_category(self, category_id: int) -> bool:
        """Supprime une catégorie (si aucune transaction associée)"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Vérifier s'il y a des transactions associées
            cursor.execute('SELECT COUNT(*) FROM transactions WHERE category_id = ?', (category_id,))
            if cursor.fetchone()[0] > 0:
                return False
            
            cursor.execute('DELETE FROM categories WHERE id = ?', (category_id,))
            return cursor.rowcount > 0
    
    def get_summary(self, start_date: str = None, end_date: str = None) -> Dict:
        """Récupère un résumé des finances"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            query = '''
                SELECT 
                    c.type,
                    SUM(t.amount) as total
                FROM transactions t
                LEFT JOIN categories c ON t.category_id = c.id
                WHERE 1=1
            '''
            params = []
            
            if start_date:
                query += ' AND t.transaction_date >= ?'
                params.append(start_date)
            
            if end_date:
                query += ' AND t.transaction_date <= ?'
                params.append(end_date)
            
            query += ' GROUP BY c.type'
            
            cursor.execute(query, params)
            results = cursor.fetchall()
            
            summary = {'income': 0, 'expense': 0, 'balance': 0}
            
            for row in results:
                if row[0] == 'income':
                    summary['income'] = row[1] or 0
                elif row[0] == 'expense':
                    summary['expense'] = row[1] or 0
            
            summary['balance'] = summary['income'] - summary['expense']
            return summary
    
    def get_category_summary(self, start_date: str = None, end_date: str = None) -> List[Dict]:
        """Récupère un résumé par catégorie"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            query = '''
                SELECT 
                    c.name,
                    c.type,
                    c.color,
                    SUM(t.amount) as total,
                    COUNT(t.id) as transaction_count
                FROM categories c
                LEFT JOIN transactions t ON c.id = t.category_id
                WHERE 1=1
            '''
            params = []
            
            if start_date:
                query += ' AND (t.transaction_date >= ? OR t.transaction_date IS NULL)'
                params.append(start_date)
            
            if end_date:
                query += ' AND (t.transaction_date <= ? OR t.transaction_date IS NULL)'
                params.append(end_date)
            
            query += ' GROUP BY c.id, c.name, c.type, c.color ORDER BY total DESC'
            
            cursor.execute(query, params)
            columns = [desc[0] for desc in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
