"""
Fenêtre des Charts and Statistics
"""

import tkinter as tk
from tkinter import ttk
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

class ChartsWindow:
    """Fenêtre pour afficher les Charts and Statistics"""
    
    def __init__(self, parent, db_manager):
        self.parent = parent
        self.db_manager = db_manager
        
        # Créer la fenêtre
        self.window = tk.Toplevel(parent)
        self.window.title("Charts and Statistics")
        self.window.geometry("1200x800")
        self.window.resizable(True, True)
        self.window.transient(parent)
        
        # Variables
        self.period_var = tk.StringVar()
        self.period_var.set("30")  # 30 derniers jours par défaut
        
        # Interface
        self.setup_ui()
        self.load_charts()
        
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
        main_frame = ttk.Frame(self.window, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # En-tête
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, text="📊 Charts and Statistics", font=('Arial', 16, 'bold'))
        title_label.pack(side=tk.LEFT)
        
        # Contrôles de période
        controls_frame = ttk.Frame(header_frame)
        controls_frame.pack(side=tk.RIGHT)
        
        ttk.Label(controls_frame, text="Période:").pack(side=tk.LEFT, padx=(0, 5))
        
        period_combo = ttk.Combobox(controls_frame, textvariable=self.period_var, width=15, state="readonly")
        period_combo['values'] = ["7 derniers jours", "30 derniers jours", "90 derniers jours", "365 derniers jours", "Toutes"]
        period_combo.set("30 derniers jours")
        period_combo.pack(side=tk.LEFT, padx=(0, 10))
        period_combo.bind('<<ComboboxSelected>>', self.on_period_change)
        
        refresh_btn = ttk.Button(controls_frame, text="🔄 Actualiser", command=self.load_charts)
        refresh_btn.pack(side=tk.LEFT)
        
        # Notebook pour les onglets
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Onglet Overview
        self.create_overview_tab()
        
        # Onglet Catégories
        self.create_categories_tab()
        
        # Onglet Évolution
        self.create_evolution_tab()
        
        # Bouton fermer
        close_btn = ttk.Button(main_frame, text="Fermer", command=self.window.destroy)
        close_btn.pack(side=tk.RIGHT, pady=(10, 0))
    
    def create_overview_tab(self):
        """Crée l'onglet Overview"""
        overview_frame = ttk.Frame(self.notebook)
        self.notebook.add(overview_frame, text="Overview")
        
        # Frame pour les statistiques textuelles
        stats_frame = ttk.LabelFrame(overview_frame, text="Résumé Financier", padding=10)
        stats_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.stats_labels_frame = ttk.Frame(stats_frame)
        self.stats_labels_frame.pack(fill=tk.X)
        
        # Frame pour le graphique en secteurs
        chart_frame = ttk.LabelFrame(overview_frame, text="Répartition Revenus/Dépenses", padding=10)
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Préparer la figure matplotlib
        self.overview_fig = Figure(figsize=(8, 6), dpi=100)
        self.overview_canvas = FigureCanvasTkAgg(self.overview_fig, chart_frame)
        self.overview_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def create_categories_tab(self):
        """Crée l'onglet des catégories"""
        categories_frame = ttk.Frame(self.notebook)
        self.notebook.add(categories_frame, text="Par Catégories")
        
        # Frame pour les graphiques des catégories
        self.categories_fig = Figure(figsize=(12, 8), dpi=100)
        self.categories_canvas = FigureCanvasTkAgg(self.categories_fig, categories_frame)
        self.categories_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def create_evolution_tab(self):
        """Crée l'onglet d'évolution temporelle"""
        evolution_frame = ttk.Frame(self.notebook)
        self.notebook.add(evolution_frame, text="Évolution")
        
        # Frame pour le graphique d'évolution
        self.evolution_fig = Figure(figsize=(12, 8), dpi=100)
        self.evolution_canvas = FigureCanvasTkAgg(self.evolution_fig, evolution_frame)
        self.evolution_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def get_date_range(self):
        """Retourne la plage de dates selon la période sélectionnée"""
        period_text = self.period_var.get()
        
        if "7 derniers jours" in period_text:
            days = 7
        elif "30 derniers jours" in period_text:
            days = 30
        elif "90 derniers jours" in period_text:
            days = 90
        elif "365 derniers jours" in period_text:
            days = 365
        else:
            return None, None
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        return start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d')
    
    def on_period_change(self, event=None):
        """Appelé quand la période change"""
        self.load_charts()
    
    def load_charts(self):
        """Charge tous les graphiques"""
        try:
            start_date, end_date = self.get_date_range()
            
            # Charger les données
            summary = self.db_manager.get_summary(start_date, end_date)
            category_summary = self.db_manager.get_category_summary(start_date, end_date)
            transactions = self.db_manager.get_transactions(start_date, end_date)
            
            # Mettre à jour les graphiques
            self.update_overview_chart(summary, category_summary)
            self.update_categories_chart(category_summary)
            self.update_evolution_chart(transactions)
            
        except Exception as e:
            print(f"Erreur lors du chargement des graphiques: {e}")
    
    def update_overview_chart(self, summary, category_summary):
        """Met à jour le graphique de Overview"""
        # Effacer les anciens graphiques
        self.overview_fig.clear()
        
        # Mettre à jour les statistiques textuelles
        for widget in self.stats_labels_frame.winfo_children():
            widget.destroy()
        
        # Créer les labels de statistiques
        stats_data = [
            ("💰 Total Income", f"{summary['income']:.2f} €", "green"),
            ("💸 Total Dépenses", f"{summary['expense']:.2f} €", "red"),
            ("💵 Balance", f"{summary['balance']:.2f} €", "green" if summary['balance'] >= 0 else "red"),
            ("📊 Nb Transactions", str(len(self.db_manager.get_transactions(*self.get_date_range()))), "blue")
        ]
        
        for i, (label, value, color) in enumerate(stats_data):
            frame = ttk.Frame(self.stats_labels_frame)
            frame.grid(row=0, column=i, padx=20, pady=10)
            
            ttk.Label(frame, text=label, font=('Arial', 10)).pack()
            ttk.Label(frame, text=value, font=('Arial', 14, 'bold'), foreground=color).pack()
        
        # Graphique en secteurs pour les catégories de dépenses
        if category_summary:
            ax = self.overview_fig.add_subplot(111)
            
            # Filtrer les dépenses avec un montant > 0
            expenses = [cat for cat in category_summary if cat['type'] == 'expense' and cat.get('total', 0) and cat.get('total', 0) > 0]
            
            if expenses:
                labels = [cat['name'] for cat in expenses]
                sizes = [cat.get('total', 0) for cat in expenses]
                colors = [cat['color'] if cat['color'] else '#3498db' for cat in expenses]
                
                # Créer le graphique en secteurs
                wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
                
                # Améliorer l'apparence
                for autotext in autotexts:
                    autotext.set_color('white')
                    autotext.set_fontweight('bold')
                
                ax.set_title('Répartition des Dépenses par Catégorie', fontsize=14, fontweight='bold', pad=20)
            else:
                ax.text(0.5, 0.5, 'Aucune dépense trouvée', ha='center', va='center', transform=ax.transAxes, fontsize=14)
                ax.set_title('Répartition des Dépenses par Catégorie', fontsize=14, fontweight='bold', pad=20)
        
        self.overview_canvas.draw()
    
    def update_categories_chart(self, category_summary):
        """Met à jour le graphique des catégories"""
        self.categories_fig.clear()
        
        if not category_summary:
            ax = self.categories_fig.add_subplot(111)
            ax.text(0.5, 0.5, 'Aucune donnée disponible', ha='center', va='center', transform=ax.transAxes, fontsize=14)
            self.categories_canvas.draw()
            return
        
        # Séparer revenus et dépenses
        incomes = [cat for cat in category_summary if cat['type'] == 'income' and cat.get('total', 0) and cat.get('total', 0) > 0]
        expenses = [cat for cat in category_summary if cat['type'] == 'expense' and cat.get('total', 0) and cat.get('total', 0) > 0]
        
        # Créer deux sous-graphiques
        if incomes and expenses:
            ax1 = self.categories_fig.add_subplot(121)
            ax2 = self.categories_fig.add_subplot(122)
        elif incomes:
            ax1 = self.categories_fig.add_subplot(111)
            ax2 = None
        elif expenses:
            ax1 = None
            ax2 = self.categories_fig.add_subplot(111)
        else:
            ax = self.categories_fig.add_subplot(111)
            ax.text(0.5, 0.5, 'Aucune donnée disponible', ha='center', va='center', transform=ax.transAxes, fontsize=14)
            self.categories_canvas.draw()
            return
        
        # Graphique des revenus
        if incomes and ax1:
            names = [cat['name'] for cat in incomes]
            values = [cat.get('total', 0) for cat in incomes]
            colors = [cat['color'] if cat['color'] else '#27ae60' for cat in incomes]
            
            bars = ax1.bar(names, values, color=colors)
            ax1.set_title('Revenus par Catégorie', fontweight='bold')
            ax1.set_ylabel('Montant (€)')
            
            # Rotation des labels
            ax1.tick_params(axis='x', rotation=45)
            
            # Ajouter les valeurs sur les barres
            for bar, value in zip(bars, values):
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height + max(values)*0.01,
                        f'{value:.0f}€', ha='center', va='bottom', fontweight='bold')
        
        # Graphique des dépenses
        if expenses and ax2:
            names = [cat['name'] for cat in expenses]
            values = [cat.get('total', 0) for cat in expenses]
            colors = [cat['color'] if cat['color'] else '#e74c3c' for cat in expenses]
            
            bars = ax2.bar(names, values, color=colors)
            ax2.set_title('Dépenses par Catégorie', fontweight='bold')
            ax2.set_ylabel('Montant (€)')
            
            # Rotation des labels
            ax2.tick_params(axis='x', rotation=45)
            
            # Ajouter les valeurs sur les barres
            for bar, value in zip(bars, values):
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height + max(values)*0.01,
                        f'{value:.0f}€', ha='center', va='bottom', fontweight='bold')
        
        # Ajuster la mise en page
        self.categories_fig.tight_layout()
        self.categories_canvas.draw()
    
    def update_evolution_chart(self, transactions):
        """Met à jour le graphique d'évolution temporelle"""
        self.evolution_fig.clear()
        
        if not transactions:
            ax = self.evolution_fig.add_subplot(111)
            ax.text(0.5, 0.5, 'Aucune transaction trouvée', ha='center', va='center', transform=ax.transAxes, fontsize=14)
            self.evolution_canvas.draw()
            return
        
        # Organiser les données par date
        from collections import defaultdict
        daily_data = defaultdict(lambda: {'income': 0, 'expense': 0})
        
        for trans in transactions:
            date = trans['transaction_date']
            amount = trans['amount']
            trans_type = trans['category_type']
            
            if trans_type == 'income':
                daily_data[date]['income'] += amount
            elif trans_type == 'expense':
                daily_data[date]['expense'] += amount
        
        # Convertir en listes triées
        dates = sorted(daily_data.keys())
        incomes = [daily_data[date]['income'] for date in dates]
        expenses = [daily_data[date]['expense'] for date in dates]
        
        # Calculer le Balance cumulé
        cumulative_balance = []
        balance = 0
        for i, date in enumerate(dates):
            balance += incomes[i] - expenses[i]
            cumulative_balance.append(balance)
        
        # Créer le graphique
        ax = self.evolution_fig.add_subplot(111)
        
        # Convertir les dates pour matplotlib
        dates_dt = [datetime.strptime(date, '%Y-%m-%d') for date in dates]
        
        # Tracer les courbes
        ax.plot(dates_dt, cumulative_balance, 'b-', linewidth=2, label='Balance Cumulé', marker='o', markersize=4)
        
        # Ajouter une ligne de référence à 0
        ax.axhline(y=0, color='k', linestyle='--', alpha=0.5)
        
        # Configuration des axes
        ax.set_title('Évolution du Balance', fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel('Date')
        ax.set_ylabel('Montant (€)')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Rotation des dates
        self.evolution_fig.autofmt_xdate()
        
        # Colorer selon le Balance
        for i, balance in enumerate(cumulative_balance):
            color = 'green' if balance >= 0 else 'red'
            ax.plot(dates_dt[i], balance, 'o', color=color, markersize=4)
        
        self.evolution_canvas.draw()
    
    def export_chart(self, chart_type):
        """Exporte un graphique en image"""
        from tkinter import filedialog
        
        file_path = filedialog.asksaveasfilename(
            title=f"Exporter {chart_type}",
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                if chart_type == "overview":
                    self.overview_fig.savefig(file_path, dpi=300, bbox_inches='tight')
                elif chart_type == "categories":
                    self.categories_fig.savefig(file_path, dpi=300, bbox_inches='tight')
                elif chart_type == "evolution":
                    self.evolution_fig.savefig(file_path, dpi=300, bbox_inches='tight')
                
                tk.messagebox.showinfo("Succès", f"Graphique exporté vers: {file_path}")
            except Exception as e:
                tk.messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")
