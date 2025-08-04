"""
Formulaire de saisie/édition de transaction
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from typing import Dict, Optional

class TransactionForm:
    """Formulaire pour ajouter ou éditer une transaction"""
    
    def __init__(self, parent, db_manager, transaction: Optional[Dict] = None, callback=None):
        self.parent = parent
        self.db_manager = db_manager
        self.transaction = transaction
        self.callback = callback
        self.result = False
        
        # Créer la fenêtre
        self.window = tk.Toplevel(parent)
        self.window.title("Nouvelle Transaction" if not transaction else "Éditer Transaction")
        self.window.geometry("500x400")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        
        # Centrer la fenêtre
        self.center_window()
        
        # Variables
        self.amount_var = tk.StringVar()
        self.description_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.date_var = tk.StringVar()
        self.type_var = tk.StringVar()
        
        # Interface
        self.setup_ui()
        
        # Charger les données si édition
        if transaction:
            self.load_transaction_data()
        else:
            self.date_var.set(datetime.now().strftime('%Y-%m-%d'))
            self.type_var.set('expense')
    
    def center_window(self):
        """Centre la fenêtre sur le parent"""
        self.window.update_idletasks()
        x = self.parent.winfo_x() + (self.parent.winfo_width() // 2) - (self.window.winfo_width() // 2)
        y = self.parent.winfo_y() + (self.parent.winfo_height() // 2) - (self.window.winfo_height() // 2)
        self.window.geometry(f"+{x}+{y}")
    
    def setup_ui(self):
        """Configure l'interface utilisateur"""
        # Frame principal
        main_frame = ttk.Frame(self.window, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Titre
        title_text = "✏️ New Transaction" if not self.transaction else "📝 Edit Transaction"
        title_label = ttk.Label(main_frame, text=title_text, font=('Arial', 16, 'bold'))
        title_label.pack(pady=(0, 20))
        
        # Frame pour le formulaire
        form_frame = ttk.Frame(main_frame)
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # Type de transaction
        ttk.Label(form_frame, text="Transaction Type:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=5)
        
        type_frame = ttk.Frame(form_frame)
        type_frame.grid(row=0, column=1, sticky=tk.W, pady=5)
        
        self.income_radio = ttk.Radiobutton(type_frame, text="💰 Income", variable=self.type_var, 
                                          value='income', command=self.on_type_change)
        self.income_radio.pack(side=tk.LEFT, padx=(0, 20))
        
        self.expense_radio = ttk.Radiobutton(type_frame, text="💸 Expense", variable=self.type_var, 
                                           value='expense', command=self.on_type_change)
        self.expense_radio.pack(side=tk.LEFT)
        
        # Date
        ttk.Label(form_frame, text="Date:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        date_entry = ttk.Entry(form_frame, textvariable=self.date_var, width=30)
        date_entry.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        ttk.Label(form_frame, text="(Format: YYYY-MM-DD)", font=('Arial', 8), foreground='gray').grid(row=1, column=2, sticky=tk.W, padx=(10, 0), pady=5)
        
        # Montant
        ttk.Label(form_frame, text="Amount ($):", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=5)
        
        amount_entry = ttk.Entry(form_frame, textvariable=self.amount_var, width=30)
        amount_entry.grid(row=2, column=1, sticky=tk.W, pady=5)
        
        # Description
        ttk.Label(form_frame, text="Description:", font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky=tk.W, pady=5)
        
        description_entry = ttk.Entry(form_frame, textvariable=self.description_var, width=30)
        description_entry.grid(row=3, column=1, sticky=tk.W, pady=5)
        
        # Catégorie
        ttk.Label(form_frame, text="Category:", font=('Arial', 10, 'bold')).grid(row=4, column=0, sticky=tk.W, pady=5)
        
        self.category_combo = ttk.Combobox(form_frame, textvariable=self.category_var, width=27, state="readonly")
        self.category_combo.grid(row=4, column=1, sticky=tk.W, pady=5)
        
        # Charger les catégories
        self.load_categories()
        
        # Boutons
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Frame pour centrer les boutons
        center_frame = ttk.Frame(buttons_frame)
        center_frame.pack(anchor=tk.CENTER)
        
        save_btn = ttk.Button(center_frame, text="💾 Save", command=self.save_transaction, 
                             style="Accent.TButton")
        save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        cancel_btn = ttk.Button(center_frame, text="❌ Cancel", command=self.cancel)
        cancel_btn.pack(side=tk.LEFT)
        
        # Focus sur le montant
        amount_entry.focus()
        
        # Bind Enter pour sauvegarder
        self.window.bind('<Return>', lambda e: self.save_transaction())
        self.window.bind('<Escape>', lambda e: self.cancel())
    
    def load_categories(self):
        """Charge les catégories selon le type sélectionné"""
        category_type = self.type_var.get()
        categories = self.db_manager.get_categories(category_type)
        
        category_names = [cat['name'] for cat in categories]
        self.category_combo['values'] = category_names
        
        # Sélectionner la première catégorie si pas de sélection
        if category_names and not self.category_var.get():
            self.category_var.set(category_names[0])
    
    def on_type_change(self):
        """Appelé quand le type de transaction change"""
        self.load_categories()
    
    def load_transaction_data(self):
        """Charge les données de la transaction pour l'édition"""
        if not self.transaction:
            return
        
        self.amount_var.set(str(abs(self.transaction['amount'])))
        self.description_var.set(self.transaction['description'] or '')
        self.date_var.set(self.transaction['transaction_date'])
        self.type_var.set(self.transaction['category_type'])
        
        # Charger les catégories et sélectionner la bonne
        self.load_categories()
        if self.transaction['category_name']:
            self.category_var.set(self.transaction['category_name'])
    
    def validate_form(self) -> bool:
        """Valide les données du formulaire"""
        # Vérifier le montant
        try:
            amount = float(self.amount_var.get())
            if amount <= 0:
                messagebox.showerror("Error", "Le montant doit être positif")
                return False
        except ValueError:
            messagebox.showerror("Error", "Le montant doit être un nombre valide")
            return False
        
        # Vérifier la date
        try:
            datetime.strptime(self.date_var.get(), '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Error", "Invalid date format (use YYYY-MM-DD)")
            return False
        
        # Vérifier la description
        if not self.description_var.get().strip():
            messagebox.showerror("Error", "Description is required")
            return False
        
        # Vérifier la catégorie
        if not self.category_var.get():
            messagebox.showerror("Error", "Veuillez sélectionner une catégorie")
            return False
        
        return True
    
    def save_transaction(self):
        """Sauvegarde la transaction"""
        if not self.validate_form():
            return
        
        try:
            # Récupérer les données
            amount = float(self.amount_var.get())
            description = self.description_var.get().strip()
            date = self.date_var.get()
            
            # Trouver l'ID de la catégorie
            categories = self.db_manager.get_categories()
            category_id = None
            for cat in categories:
                if cat['name'] == self.category_var.get():
                    category_id = cat['id']
                    break
            
            if not category_id:
                messagebox.showerror("Error", "Catégorie non trouvée")
                return
            
            # Sauvegarder
            if self.transaction:
                # Mise à jour
                success = self.db_manager.update_transaction(
                    self.transaction['id'],
                    amount=amount,
                    description=description,
                    category_id=category_id,
                    transaction_date=date
                )
            else:
                # Nouvelle transaction
                transaction_id = self.db_manager.add_transaction(
                    amount=amount,
                    description=description,
                    category_id=category_id,
                    transaction_date=date
                )
                success = transaction_id is not None
            
            if success:
                self.result = True
                self.window.destroy()
                # Call callback if provided
                if self.callback:
                    self.callback()
            else:
                messagebox.showerror("Error", "Error saving transaction")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error saving transaction: {str(e)}")
    
    def cancel(self):
        """Annule la saisie"""
        self.window.destroy()
