#!/usr/bin/env python3
"""
Test database connectivity and methods
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    print("Testing database manager...")
    from database.db_manager import DatabaseManager
    
    print("Creating database manager instance...")
    db = DatabaseManager()
    
    print("Testing get_categories...")
    categories = db.get_categories()
    print(f"Categories found: {len(categories)}")
    for cat in categories[:3]:
        print(f"  - {cat}")
    
    print("\nTesting get_category_summary...")
    summary = db.get_category_summary()
    print(f"Summary items: {len(summary)}")
    for item in summary[:3]:
        print(f"  - {item}")
        
    print("\nTesting get_summary...")
    overall_summary = db.get_summary()
    print(f"Overall summary: {overall_summary}")
    
    print("\n✅ Database tests completed successfully!")
    
except Exception as e:
    print(f"❌ Error during database test: {str(e)}")
    import traceback
    traceback.print_exc()
