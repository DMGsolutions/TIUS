#!/usr/bin/env python3
"""
Complete Budget Manager
Personal financial management application with modern tkinter interface
"""

import tkinter as tk
from tkinter import messagebox
import os
import sys

# Ajouter le répertoire courant au path pour les imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import BudgetManagerApp

def main():
    """Main entry point of the application"""
    try:
        app = BudgetManagerApp()
        app.run()
    except Exception as e:
        messagebox.showerror("Error", f"Error starting application: {str(e)}")

if __name__ == "__main__":
    main()
