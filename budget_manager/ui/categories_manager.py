"""
Gestionnaire de catégories
"""

import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
from typing import Dict, List

class CategoriesManager:
    """Gestionnaire pour les catégories de transactions"""
    
    def __init__(self, parent, db_manager, callback=None):
        self.parent = parent
        self.db_manager = db_manager
        self.callback = callback
        
        # Créer la fenêtre
        self.window = tk.Toplevel(parent)
        self.window.title("Gestion des Catégories")
        self.window.geometry("700x500")
        self.window.resizable(True, True)
        self.window.transient(parent)
        self.window.grab_set()
        
        # Variables
        self.selected_category = None
        
        # Interface
        self.setup_ui()
        self.load_categories()
        
        # Centrer la fenêtre
        self.center_window()
    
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
        title_label = ttk.Label(main_frame, text="🏷️ Category Management", font=('Arial', 16, 'bold'))
        title_label.pack(pady=(0, 20))
        
        # Frame pour la liste et le formulaire
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Panneau gauche - Liste des catégories
        left_panel = ttk.LabelFrame(content_frame, text="Existing Categories", padding=10)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.create_categories_list(left_panel)
        
        # Panneau droit - Formulaire
        right_panel = ttk.LabelFrame(content_frame, text="Add/Éditer Catégorie", padding=10)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        self.create_form(right_panel)
        
        # Boutons en bas
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(20, 0))
        
        close_btn = ttk.Button(buttons_frame, text="Fermer", command=self.window.destroy)
        close_btn.pack(side=tk.RIGHT)
    
    def create_categories_list(self, parent):
        """Crée la liste des catégories"""
        # Frame pour le treeview
        tree_frame = ttk.Frame(parent)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview
        columns = ('name', 'type', 'color', 'usage')
        self.categories_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
        
        # Configuration des colonnes
        self.categories_tree.heading('name', text='Nom')
        self.categories_tree.heading('type', text='Type')
        self.categories_tree.heading('color', text='Couleur')
        self.categories_tree.heading('usage', text='Utilisations')
        
        self.categories_tree.column('name', width=150)
        self.categories_tree.column('type', width=80, anchor=tk.CENTER)
        self.categories_tree.column('color', width=80, anchor=tk.CENTER)
        self.categories_tree.column('usage', width=80, anchor=tk.CENTER)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.categories_tree.yview)
        self.categories_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack
        self.categories_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind events
        self.categories_tree.bind('<<TreeviewSelect>>', self.on_category_select)
        self.categories_tree.bind('<Double-1>', self.edit_category)
        
        # Menu contextuel
        self.create_context_menu()
        self.categories_tree.bind('<Button-3>', self.show_context_menu)
        
        # Boutons d'action
        actions_frame = ttk.Frame(parent)
        actions_frame.pack(fill=tk.X, pady=(10, 0))
        
        edit_btn = ttk.Button(actions_frame, text="✏️ Éditer", command=self.edit_category)
        edit_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        delete_btn = ttk.Button(actions_frame, text="🗑️ Delete", command=self.delete_category)
        delete_btn.pack(side=tk.LEFT, padx=5)
    
    def create_form(self, parent):
        """Crée le formulaire d'ajout/édition"""
        # Variables
        self.form_name_var = tk.StringVar()
        self.form_type_var = tk.StringVar()
        self.form_color_var = tk.StringVar()
        self.form_color_var.set('#3498db')  # Couleur par défaut
        
        # Nom
        ttk.Label(parent, text="Name:").grid(row=0, column=0, sticky=tk.W, pady=5)
        name_entry = ttk.Entry(parent, textvariable=self.form_name_var, width=20)
        name_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        # Type
        ttk.Label(parent, text="Type:").grid(row=1, column=0, sticky=tk.W, pady=5)
        type_frame = ttk.Frame(parent)
        type_frame.grid(row=1, column=1, pady=5, padx=(10, 0), sticky=tk.W)
        
        income_radio = ttk.Radiobutton(type_frame, text="Revenu", variable=self.form_type_var, value='income')
        income_radio.pack(anchor=tk.W)
        
        expense_radio = ttk.Radiobutton(type_frame, text="Dépense", variable=self.form_type_var, value='expense')
        expense_radio.pack(anchor=tk.W)
        
        self.form_type_var.set('expense')  # Par défaut
        
        # Couleur
        ttk.Label(parent, text="Color:").grid(row=2, column=0, sticky=tk.W, pady=5)
        color_frame = ttk.Frame(parent)
        color_frame.grid(row=2, column=1, pady=5, padx=(10, 0), sticky=tk.W)
        
        self.color_label = tk.Label(color_frame, width=5, height=2, bg=self.form_color_var.get(), relief='solid', borderwidth=1)
        self.color_label.pack(side=tk.LEFT)
        
        color_btn = ttk.Button(color_frame, text="Changer", command=self.choose_color)
        color_btn.pack(side=tk.LEFT, padx=(5, 0))
        
        # Aperçu de la couleur
        self.update_color_preview()
        
        # Boutons
        buttons_frame = ttk.Frame(parent)
        buttons_frame.grid(row=3, column=0, columnspan=2, pady=(20, 0))
        
        self.save_btn = ttk.Button(buttons_frame, text="💾 Add", command=self.save_category, style="Accent.TButton")
        self.save_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        clear_btn = ttk.Button(buttons_frame, text="🔄 Effacer", command=self.clear_form)
        clear_btn.pack(side=tk.LEFT)
        
        # État initial
        self.editing_category_id = None
    
    def create_context_menu(self):
        """Crée le menu contextuel"""
        self.context_menu = tk.Menu(self.window, tearoff=0)
        self.context_menu.add_command(label="✏️ Éditer", command=self.edit_category)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="🗑️ Delete", command=self.delete_category)
    
    def load_categories(self):
        """Charge les catégories dans le treeview"""
        # Vider le treeview
        for item in self.categories_tree.get_children():
            self.categories_tree.delete(item)
        
        # Charger les catégories
        categories = self.db_manager.get_categories()
        
        for cat in categories:
            # Compter les utilisations
            transactions = self.db_manager.get_transactions(category_id=cat['id'])
            usage_count = len(transactions)
            
            # Type en français
            type_text = "Revenu" if cat['type'] == 'income' else "Dépense"
            
            # Insérer dans le treeview
            item = self.categories_tree.insert('', 'end', values=(
                cat['name'],
                type_text,
                cat['color'],
                usage_count
            ))
            
            # Stocker l'ID de la catégorie
            self.categories_tree.set(item, '#1', cat['id'])  # ID stocké de manière cachée
    
    def on_category_select(self, event):
        """Appelé quand une catégorie est sélectionnée"""
        selection = self.categories_tree.selection()
        if selection:
            item = selection[0]
            values = self.categories_tree.item(item, 'values')
            self.selected_category = {
                'name': values[0],
                'type': 'income' if values[1] == 'Revenu' else 'expense',
                'color': values[2]
            }
    
    def edit_category(self, event=None):
        """Édite la catégorie sélectionnée"""
        selection = self.categories_tree.selection()
        if not selection:
            messagebox.showwarning("Attention", "Veuillez sélectionner une catégorie à éditer")
            return
        
        # Récupérer les données de la catégorie
        categories = self.db_manager.get_categories()
        item = selection[0]
        values = self.categories_tree.item(item, 'values')
        
        # Trouver la catégorie complète
        selected_cat = None
        for cat in categories:
            if cat['name'] == values[0]:
                selected_cat = cat
                break
        
        if not selected_cat:
            return
        
        # Remplir le formulaire
        self.form_name_var.set(selected_cat['name'])
        self.form_type_var.set(selected_cat['type'])
        self.form_color_var.set(selected_cat['color'])
        self.update_color_preview()
        
        # Mode édition
        self.editing_category_id = selected_cat['id']
        self.save_btn.config(text="💾 Update")
    
    def delete_category(self):
        """Supprime la catégorie sélectionnée"""
        selection = self.categories_tree.selection()
        if not selection:
            messagebox.showwarning("Attention", "Veuillez sélectionner une catégorie à Delete")
            return
        
        # Récupérer les données de la catégorie
        categories = self.db_manager.get_categories()
        item = selection[0]
        values = self.categories_tree.item(item, 'values')
        
        # Trouver la catégorie complète
        selected_cat = None
        for cat in categories:
            if cat['name'] == values[0]:
                selected_cat = cat
                break
        
        if not selected_cat:
            return
        
        # Confirmer la suppression
        if messagebox.askyesno("Confirmation", f"Êtes-vous sûr de vouloir Delete la catégorie '{selected_cat['name']}' ?\n\nNote: La suppression n'est possible que si aucune transaction n'utilise cette catégorie."):
            if self.db_manager.delete_category(selected_cat['id']):
                self.load_categories()
                messagebox.showinfo("Succès", "Catégorie supprimée avec succès")
                # Call callback if provided
                if self.callback:
                    self.callback()
            else:
                messagebox.showerror("Error", "Impossible de Delete cette catégorie car elle est utilisée par des transactions")
    
    def save_category(self):
        """Sauvegarde la catégorie"""
        # Validation
        name = self.form_name_var.get().strip()
        if not name:
            messagebox.showerror("Error", "Le nom de la catégorie est obligatoire")
            return
        
        if not self.form_type_var.get():
            messagebox.showerror("Error", "Veuillez sélectionner un type")
            return
        
        try:
            if self.editing_category_id:
                # Mode édition - non implémenté dans la base pour l'instant
                messagebox.showinfo("Information", "L'édition de catégories n'est pas encore disponible")
            else:
                # Nouvelle catégorie
                category_id = self.db_manager.add_category(
                    name=name,
                    category_type=self.form_type_var.get(),
                    color=self.form_color_var.get()
                )
                
                if category_id:
                    self.load_categories()
                    self.clear_form()
                    messagebox.showinfo("Succès", "Catégorie ajoutée avec succès")
                    # Call callback if provided
                    if self.callback:
                        self.callback()
                else:
                    messagebox.showerror("Error", "Erreur lors de l'ajout de la catégorie")
                    
        except Exception as e:
            messagebox.showerror("Error", f"Erreur: {str(e)}")
    
    def clear_form(self):
        """Efface le formulaire"""
        self.form_name_var.set('')
        self.form_type_var.set('expense')
        self.form_color_var.set('#3498db')
        self.update_color_preview()
        self.editing_category_id = None
        self.save_btn.config(text="💾 Add")
    
    def choose_color(self):
        """Ouvre le sélecteur de couleur"""
        color = colorchooser.askcolor(color=self.form_color_var.get())[1]
        if color:
            self.form_color_var.set(color)
            self.update_color_preview()
    
    def update_color_preview(self):
        """Met à jour l'aperçu de la couleur"""
        self.color_label.config(bg=self.form_color_var.get())
    
    def show_context_menu(self, event):
        """Affiche le menu contextuel"""
        selection = self.categories_tree.selection()
        if selection:
            self.context_menu.post(event.x_root, event.y_root)
