#!/usr/bin/env python3
"""
Clean up duplicate categories - remove French versions, keep English ones
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db_manager import DatabaseManager
import sqlite3

def clean_categories():
    """Remove French duplicate categories, keep English ones"""
    
    # Categories to remove (French versions that have English equivalents)
    french_to_remove = [
        'Alimentation',  # Keep 'Food'
        'Logement',      # Keep 'Housing'  
        'Transport',     # Keep 'Transportation'
        'Santé',         # Keep 'Healthcare'
        'Éducation',     # Keep 'Education'
        'Loisirs',       # Keep 'Entertainment'
        'Salaire',       # Keep 'Salary'
        'Investissements', # Keep 'Investments'
        'Autres'         # Keep 'Other'
    ]
    
    # Translations for remaining French categories
    translations = {
        'Freelance': 'Freelance',  # Already in English
        'Éducation': 'Education'   # Already exists, will be removed
    }
    
    db = DatabaseManager()
    
    try:
        # Get current categories
        categories = db.get_categories()
        print(f"Found {len(categories)} categories initially...")
        
        # Remove French duplicates
        removed_count = 0
        with sqlite3.connect(db.db_path) as conn:
            cursor = conn.cursor()
            
            for cat in categories:
                if cat['name'] in french_to_remove:
                    print(f"🗑️  Removing French duplicate: '{cat['name']}'")
                    cursor.execute('DELETE FROM categories WHERE id = ?', (cat['id'],))
                    removed_count += 1
        
        print(f"\n✅ Cleanup complete! {removed_count} French duplicates removed.")
        
        # Show final categories
        print("\nFinal categories:")
        final_categories = db.get_categories()
        for cat in sorted(final_categories, key=lambda x: (x['type'], x['name'])):
            print(f"  - {cat['name']} ({cat['type']})")
            
        print(f"\nTotal categories: {len(final_categories)}")
            
    except Exception as e:
        print(f"❌ Error during cleanup: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    clean_categories()
