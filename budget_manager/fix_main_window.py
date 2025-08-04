#!/usr/bin/env python3
"""
Script pour corriger les erreurs dans main_window.py
"""

# Lire le fichier et le corriger
with open('ui/main_window.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Corrections principales
corrections = [
    ('get_Transactions', 'get_transactions'),
    ('Transactions_tree', 'transactions_tree'),
    ('current_Transactions', 'current_transactions'),
    (' €', ' $'),
    ('€', '$'),
    ('Revenus:', 'Income:'),
    ('Dépenses:', 'Expenses:'),
    ('Solde:', 'Balance:'),
    ('Sans catégorie', 'No category'),
    ('💰 Gestionnaire de Budget', '💰 Budget Manager'),
    ('Résumé', 'Summary'),
    ('Filtres', 'Filters'),
    ('Du:', 'From:'),
    ('Au:', 'To:'),
    ('Catégorie:', 'Category:'),
    ('Top Catégories (Dépenses)', 'Top Categories (Expenses)'),
    ('Top Catégories (Revenus)', 'Top Categories (Income)'),
    ('Aucune dépense trouvée', 'No expenses found'),
    ('Aucun revenu trouvé', 'No income found'),
    ('Transactions)', 'transactions)'),
    ('Template Excel', 'Excel Template'),
    ('Dupliquer', 'Duplicate')
]

for old, new in corrections:
    content = content.replace(old, new)

# Écrire le fichier corrigé
with open('ui/main_window.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Corrections appliquées avec succès!")
