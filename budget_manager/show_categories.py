#!/usr/bin/env python3

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db_manager import DatabaseManager

db = DatabaseManager()
cats = db.get_categories()
print('All categories:')
for cat in cats:
    print(f'  {cat["id"]:3d}: {cat["name"]} ({cat["type"]})')
