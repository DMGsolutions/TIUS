"""
Style moderne pour l'interface tkinter
"""

import tkinter as tk
from tkinter import ttk

class ModernStyle:
    """Classe pour appliquer un style moderne à l'interface tkinter"""
    
    def __init__(self, root):
        self.root = root
        self.setup_style()
    
    def setup_style(self):
        """Configure le style moderne"""
        # Configuration du style ttk
        style = ttk.Style()
        
        # Thème de base
        style.theme_use('clam')
        
        # Couleurs modernes
        self.colors = {
            'primary': '#3498db',      # Bleu
            'secondary': '#2ecc71',    # Vert
            'accent': '#e74c3c',       # Rouge
            'warning': '#f39c12',      # Orange
            'dark': '#2c3e50',         # Bleu foncé
            'light': '#ecf0f1',        # Gris clair
            'white': '#ffffff',
            'text': '#2c3e50',
            'text_light': '#7f8c8d'
        }
        
        # Configuration des widgets
        
        # Frame
        style.configure('TFrame', background=self.colors['white'])
        
        # LabelFrame
        style.configure('TLabelframe', 
                       background=self.colors['white'],
                       borderwidth=1,
                       relief='solid')
        style.configure('TLabelframe.Label',
                       background=self.colors['white'],
                       foreground=self.colors['text'],
                       font=('Arial', 9, 'bold'))
        
        # Label
        style.configure('TLabel',
                       background=self.colors['white'],
                       foreground=self.colors['text'],
                       font=('Arial', 9))
        
        # Button
        style.configure('TButton',
                       background=self.colors['light'],
                       foreground=self.colors['text'],
                       borderwidth=1,
                       focuscolor='none',
                       padding=(10, 5),
                       font=('Arial', 9))
        
        style.map('TButton',
                 background=[('active', self.colors['primary']),
                           ('pressed', self.colors['dark'])],
                 foreground=[('active', self.colors['white']),
                           ('pressed', self.colors['white'])])
        
        # Bouton accent
        style.configure('Accent.TButton',
                       background=self.colors['primary'],
                       foreground=self.colors['white'],
                       borderwidth=0,
                       focuscolor='none',
                       padding=(15, 8),
                       font=('Arial', 9, 'bold'))
        
        style.map('Accent.TButton',
                 background=[('active', self.colors['secondary']),
                           ('pressed', self.colors['dark'])])
        
        # Entry
        style.configure('TEntry',
                       fieldbackground=self.colors['white'],
                       borderwidth=1,
                       insertcolor=self.colors['text'],
                       padding=5,
                       font=('Arial', 9))
        
        # Combobox
        style.configure('TCombobox',
                       fieldbackground=self.colors['white'],
                       borderwidth=1,
                       padding=5,
                       font=('Arial', 9))
        
        # Treeview
        style.configure('Treeview',
                       background=self.colors['white'],
                       foreground=self.colors['text'],
                       fieldbackground=self.colors['white'],
                       borderwidth=1,
                       font=('Arial', 9))
        
        style.configure('Treeview.Heading',
                       background=self.colors['light'],
                       foreground=self.colors['text'],
                       borderwidth=1,
                       font=('Arial', 9, 'bold'))
        
        style.map('Treeview',
                 background=[('selected', self.colors['primary'])],
                 foreground=[('selected', self.colors['white'])])
        
        # Scrollbar
        style.configure('TScrollbar',
                       background=self.colors['light'],
                       troughcolor=self.colors['white'],
                       borderwidth=0,
                       arrowcolor=self.colors['text'])
        
        # Notebook (onglets)
        style.configure('TNotebook',
                       background=self.colors['white'],
                       borderwidth=0)
        
        style.configure('TNotebook.Tab',
                       background=self.colors['light'],
                       foreground=self.colors['text'],
                       padding=(20, 10),
                       font=('Arial', 9))
        
        style.map('TNotebook.Tab',
                 background=[('selected', self.colors['primary'])],
                 foreground=[('selected', self.colors['white'])])
        
        # Progressbar
        style.configure('TProgressbar',
                       background=self.colors['primary'],
                       troughcolor=self.colors['light'],
                       borderwidth=0,
                       lightcolor=self.colors['primary'],
                       darkcolor=self.colors['primary'])
        
        # Configuration de la fenêtre principale
        self.root.configure(bg=self.colors['white'])
        
        # Configuration des polices par défaut
        self.root.option_add('*Font', 'Arial 9')
    
    def create_title_label(self, parent, text, size=16):
        """Crée un label de titre stylisé"""
        return tk.Label(parent,
                       text=text,
                       font=('Arial', size, 'bold'),
                       fg=self.colors['dark'],
                       bg=self.colors['white'])
    
    def create_success_label(self, parent, text):
        """Crée un label de succès"""
        return tk.Label(parent,
                       text=text,
                       font=('Arial', 9),
                       fg=self.colors['secondary'],
                       bg=self.colors['white'])
    
    def create_error_label(self, parent, text):
        """Crée un label d'erreur"""
        return tk.Label(parent,
                       text=text,
                       font=('Arial', 9),
                       fg=self.colors['accent'],
                       bg=self.colors['white'])
    
    def create_warning_label(self, parent, text):
        """Crée un label d'avertissement"""
        return tk.Label(parent,
                       text=text,
                       font=('Arial', 9),
                       fg=self.colors['warning'],
                       bg=self.colors['white'])
