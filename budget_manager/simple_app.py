#!/usr/bin/env python3
"""Version simplifiée pour tester"""

import tkinter as tk
from tkinter import ttk
from database.db_manager import DatabaseManager
from ui.modern_style import ModernStyle

class SimpleBudgetApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Gestionnaire de Budget")
        self.root.geometry("800x600")
        
        # Initialiser la base de données
        self.db = DatabaseManager()
        
        # Appliquer le style moderne
        self.style = ModernStyle(self.root)
        
        # Interface simple
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Titre simple
        title_label = ttk.Label(main_frame, text="💰 Gestionnaire de Budget")
        title_label.pack(pady=10)
        
        # Message de bienvenue
        welcome_label = ttk.Label(main_frame, text="Application lancée avec succès!")
        welcome_label.pack(pady=10)
        
        # Fermer proprement
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def on_closing(self):
        """Fermeture propre de l'application"""
        if self.db:
            self.db.close()
        self.root.destroy()
    
    def run(self):
        """Lance l'application"""
        self.root.mainloop()

if __name__ == "__main__":
    try:
        app = SimpleBudgetApp()
        app.run()
    except Exception as e:
        print(f"Erreur: {e}")
        import traceback
        traceback.print_exc()
