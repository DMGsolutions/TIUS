#!/usr/bin/env python3
"""
Fix categories in database - translate from French to English
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db_manager import DatabaseManager

def translate_categories():
    """Translate existing French categories to English"""
    translations = {
        'Alimentation': 'Food',
        'Autres': 'Other',
        'Divertissement': 'Entertainment',
        'Education': 'Education',
        'Logement': 'Housing',
        'Santé': 'Health',
        'Transport': 'Transportation',
        'Vêtements': 'Clothing',
        'Salaire': 'Salary',
        'Autres revenus': 'Other Income',
        'Cadeaux reçus': 'Gifts Received',
        'Freelance': 'Freelance',
        'Investissements': 'Investments'
    }
    
    db = DatabaseManager()
    
    try:
        # Get current categories
        categories = db.get_categories()
        print(f"Found {len(categories)} categories to check for translation...")
        
        # Translate each category
        translated_count = 0
        for cat in categories:
            old_name = cat['name']
            if old_name in translations:
                new_name = translations[old_name]
                
                # Update in database
                import sqlite3
                with sqlite3.connect(db.db_path) as conn:
                    cursor = conn.cursor()
                    cursor.execute('UPDATE categories SET name = ? WHERE id = ?', (new_name, cat['id']))
                    
                print(f"✅ Translated: '{old_name}' → '{new_name}'")
                translated_count += 1
            else:
                print(f"⏭️  Keeping: '{old_name}' (already in English or no translation needed)")
        
        print(f"\n🎉 Translation complete! {translated_count} categories translated.")
        
        # Show final categories
        print("\nFinal categories:")
        final_categories = db.get_categories()
        for cat in final_categories:
            print(f"  - {cat['name']} ({cat['type']})")
            
    except Exception as e:
        print(f"❌ Error during translation: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    translate_categories()
