"""
Main user interface for the budget manager
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import threading

from database.db_manager import DatabaseManager
from utils.excel_manager import ExcelManager
from ui.transaction_form import TransactionForm
from ui.charts import ChartsWindow
from ui.categories_manager import CategoriesManager

class BudgetManagerApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("💰 Budget Manager")
        self.root.geometry("1400x800")
        self.root.minsize(1000, 600)
        
        # Initialize database
        self.db_manager = DatabaseManager()
        
        # Initialize Excel manager
        self.excel_manager = ExcelManager(self.db_manager)
        
        # Variables
        self.current_transactions = []
        
        # Setup UI
        self.setup_ui()
        self.setup_menu()
        
        # Load data
        self.load_data()
        
    def setup_ui(self):
        """Configure the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        self.create_header(main_frame)
        
        # Main content
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Left panel - Transaction List  
        left_panel = ttk.LabelFrame(content_frame, text="Transactions", padding=10)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Controls
        self.create_controls(left_panel)
        self.create_transactions_panel(left_panel)
        
        # Right panel - Statistics
        right_panel = ttk.LabelFrame(content_frame, text="Statistics", padding=10)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        self.create_info_panel(right_panel)
        
    def create_header(self, parent):
        """Creates the header with title and summary"""
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Title
        title_label = ttk.Label(
            header_frame, 
            text="💰 Budget Manager"
        )
        title_label.pack(side=tk.LEFT)
        
        # Configure font after creation
        try:
            title_label.configure(font=("Arial", 24, "bold"))
        except:
            # If font doesn't work, use default font
            title_label.configure(font=("Arial", 20, "bold"))
        
        # Financial summary frame
        summary_frame = ttk.LabelFrame(header_frame, text="Summary", padding=10)
        summary_frame.pack(side=tk.RIGHT, padx=(20, 0))
        
        # Summary labels
        self.income_label = ttk.Label(summary_frame, text="Income: 0.00 $", foreground="green")
        self.income_label.grid(row=0, column=0, padx=10)
        
        self.expense_label = ttk.Label(summary_frame, text="Expenses: 0.00 $", foreground="red")
        self.expense_label.grid(row=0, column=1, padx=10)
        
        self.balance_label = ttk.Label(summary_frame, text="Balance: 0.00 $")
        self.balance_label.configure(font=("Arial", 10, "bold"))
        self.balance_label.grid(row=0, column=2, padx=10)
    
    def create_controls(self, parent):
        """Creates filtering and action controls"""
        # Controls container
        controls_frame = ttk.Frame(parent)
        controls_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Filters frame
        filters_frame = ttk.LabelFrame(controls_frame, text="Filters", padding=5)
        filters_frame.pack(fill=tk.X, pady=(0, 5))
        
        # Date filter
        ttk.Label(filters_frame, text="From:").grid(row=0, column=0, padx=5, sticky=tk.W)
        self.start_date_var = tk.StringVar()
        start_date_entry = ttk.Entry(filters_frame, textvariable=self.start_date_var, width=12)
        start_date_entry.grid(row=0, column=1, padx=5)
        start_date_entry.insert(0, (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
        
        ttk.Label(filters_frame, text="To:").grid(row=0, column=2, padx=5, sticky=tk.W)
        self.end_date_var = tk.StringVar()
        end_date_entry = ttk.Entry(filters_frame, textvariable=self.end_date_var, width=12)
        end_date_entry.grid(row=0, column=3, padx=5)
        end_date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        # Category filter
        ttk.Label(filters_frame, text="Category:").grid(row=0, column=4, padx=5, sticky=tk.W)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(filters_frame, textvariable=self.category_var, width=15)
        self.category_combo.grid(row=0, column=5, padx=5)
        
        # Filter buttons
        ttk.Button(filters_frame, text="Apply", command=self.apply_filters).grid(row=0, column=6, padx=5)
        ttk.Button(filters_frame, text="Reset", command=self.reset_filters).grid(row=0, column=7, padx=5)
        
        # Buttons container
        buttons_container = ttk.Frame(controls_frame)
        buttons_container.pack(fill=tk.X, pady=(5, 0))
        
        # Action buttons
        actions_frame = ttk.LabelFrame(buttons_container, text="Actions", padding=5)
        actions_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        button_configs = [
            ("➕ Add", self.add_transaction),
            ("✏️ Edit", self.edit_transaction),
            ("🗑️ Delete", self.delete_transaction),
            ("📁 Categories", self.manage_categories),
            ("📊 Charts", self.show_charts),
        ]
        
        for i, (text, command) in enumerate(button_configs):
            ttk.Button(actions_frame, text=text, command=command).pack(side=tk.LEFT, padx=2, pady=2)
        
        # IO buttons
        io_frame = ttk.LabelFrame(buttons_container, text="Import/Export", padding=5)
        io_frame.pack(side=tk.RIGHT, padx=(5, 0))
        
        ttk.Button(io_frame, text="📤 Export", command=self.export_excel).pack(side=tk.LEFT, padx=2, pady=2)
        ttk.Button(io_frame, text="📥 Import", command=self.import_excel).pack(side=tk.LEFT, padx=2, pady=2)
        ttk.Button(io_frame, text="📋 Template", command=self.create_template).pack(side=tk.LEFT, padx=2, pady=2)
        
    def create_transactions_panel(self, parent):
        """Creates the transactions panel"""
        # Title
        title_frame = ttk.Frame(parent)
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = ttk.Label(title_frame, text="📋 Transactions")
        title_label.configure(font=("Arial", 14, "bold"))
        title_label.pack(side=tk.LEFT)
        
        # Transaction counter
        self.transaction_count_label = ttk.Label(title_frame, text="(0 transactions)")
        self.transaction_count_label.pack(side=tk.RIGHT)
        
        # Treeview frame
        tree_frame = ttk.Frame(parent)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview for transactions
        columns = ('date', 'description', 'category', 'amount')
        self.transactions_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
        
        # Column configuration
        self.transactions_tree.heading('date', text='Date')
        self.transactions_tree.heading('description', text='Description')
        self.transactions_tree.heading('category', text='Category')
        self.transactions_tree.heading('amount', text='Amount')
        
        self.transactions_tree.column('date', width=100, anchor=tk.CENTER)
        self.transactions_tree.column('description', width=250)
        self.transactions_tree.column('category', width=150)
        self.transactions_tree.column('amount', width=100, anchor=tk.E)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.transactions_tree.yview)
        self.transactions_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack
        self.transactions_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Context menu
        self.setup_context_menu()
        
        # Bindings
        self.transactions_tree.bind('<Double-1>', self.edit_transaction)
        self.transactions_tree.bind('<Button-3>', self.show_context_menu)
        
    def setup_context_menu(self):
        """Setup right-click context menu"""
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="✏️ Edit", command=self.edit_transaction)
        self.context_menu.add_command(label="📋 Duplicate", command=self.duplicate_transaction)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="🗑️ Delete", command=self.delete_transaction)
        
    def create_info_panel(self, parent):
        """Creates the information panel"""
        # Statistics text widget
        self.stats_text = tk.Text(parent, width=30, height=25, wrap=tk.WORD, font=("Consolas", 9))
        
        # Scrollbar for text widget
        stats_scrollbar = ttk.Scrollbar(parent, orient=tk.VERTICAL, command=self.stats_text.yview)
        self.stats_text.configure(yscrollcommand=stats_scrollbar.set)
        
        # Pack text widget and scrollbar
        self.stats_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        stats_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Initial help text
        help_text = '''💡 Welcome to Budget Manager!

🔍 Filter transactions by date and category
➕ Add new transactions
✏️ Edit existing transactions  
🗑️ Delete unwanted transactions
📊 View charts and statistics
📁 Manage categories
📤📥 Import/Export Excel files

💡 Tips:
• Double-click a transaction to edit
• Right-click for context menu
• Use date filters to view specific periods
• Charts provide visual insights

Statistics will appear here when you have data.'''
        
        self.stats_text.insert(1.0, help_text)
        self.stats_text.config(state=tk.DISABLED)
        
    def setup_menu(self):
        """Setup application menu"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Excel", command=self.export_excel)
        file_menu.add_command(label="Import Excel", command=self.import_excel)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Manage Categories", command=self.manage_categories)
        tools_menu.add_command(label="Charts", command=self.show_charts)
        
    def load_data(self):
        """Load initial data"""
        self.load_categories()
        self.load_transactions()
        self.update_summary()
        self.update_statistics()
        
    def load_categories(self):
        """Load categories into combo box"""
        try:
            categories = self.db_manager.get_categories()
            category_names = ['All'] + [cat['name'] for cat in categories]
            self.category_combo['values'] = category_names
            self.category_combo.set('All')
        except Exception as e:
            messagebox.showerror("Error", f"Error loading categories: {str(e)}")
            
    def load_transactions(self):
        """Load and display transactions"""
        try:
            start_date = self.start_date_var.get() if self.start_date_var.get() else None
            end_date = self.end_date_var.get() if self.end_date_var.get() else None
            
            # Get category filter
            category_name = self.category_var.get()
            category_id = None
            if category_name and category_name != 'All':
                categories = self.db_manager.get_categories()
                for cat in categories:
                    if cat['name'] == category_name:
                        category_id = cat['id']
                        break
            
            transactions = self.db_manager.get_transactions(start_date, end_date, category_id)
            
            # Clear treeview
            for item in self.transactions_tree.get_children():
                self.transactions_tree.delete(item)
            
            # Add transactions
            for trans in transactions:
                amount_str = f"{trans['amount']:.2f} $"
                if trans['category_type'] == 'expense':
                    amount_str = f"-{abs(trans['amount']):.2f} $"
                elif trans['category_type'] == 'income':
                    amount_str = f"+{trans['amount']:.2f} $"
                
                item = self.transactions_tree.insert('', 'end', values=(
                    trans['transaction_date'],
                    trans['description'],
                    trans['category_name'] or 'No category',
                    amount_str
                ))
                
                # Color code by type
                if trans['category_type'] == 'expense':
                    self.transactions_tree.set(item, 'amount', f"-{abs(trans['amount']):.2f} $")
                elif trans['category_type'] == 'income':
                    self.transactions_tree.set(item, 'amount', f"+{trans['amount']:.2f} $")
            
            # Update counter
            self.transaction_count_label.config(text=f"({len(transactions)} transactions)")
            
            # Store transactions for actions
            self.current_transactions = transactions
            
        except Exception as e:
            messagebox.showerror("Error", f"Error loading transactions: {str(e)}")
    
    def update_summary(self):
        """Update financial summary"""
        start_date = self.start_date_var.get() if self.start_date_var.get() else None
        end_date = self.end_date_var.get() if self.end_date_var.get() else None
        
        summary = self.db_manager.get_summary(start_date, end_date)
        
        self.income_label.config(text=f"Income: {summary['income']:.2f} $")
        self.expense_label.config(text=f"Expenses: {summary['expense']:.2f} $")
        
        # Color balance based on positive/negative
        self.balance_label.config(
            text=f"Balance: {summary['balance']:.2f} $",
            foreground="green" if summary['balance'] >= 0 else "red"
        )
    
    def update_statistics(self):
        """Update statistics panel"""
        try:
            start_date = self.start_date_var.get() if self.start_date_var.get() else None
            end_date = self.end_date_var.get() if self.end_date_var.get() else None
            
            # Enable text widget for editing
            self.stats_text.config(state=tk.NORMAL)
            self.stats_text.delete(1.0, tk.END)
            
            # Try to get category summary
            try:
                category_summary = self.db_manager.get_category_summary(start_date, end_date)
            except Exception as e:
                # If category summary fails, show basic info
                self.stats_text.insert(1.0, f"📊 FINANCIAL STATISTICS\n\nDatabase connection issue.\nTrying to load basic data...\n\nError: {str(e)}")
                self.stats_text.config(state=tk.DISABLED)
                return
            
            # Build statistics text
            stats_text = "📊 FINANCIAL STATISTICS\n\n"
            
            # Expenses section
            stats_text += "💸 TOP EXPENSES:\n"
            expenses = [cat for cat in category_summary if cat['type'] == 'expense' and cat.get('total') is not None and cat.get('total') > 0]
            expenses.sort(key=lambda x: x.get('total') or 0, reverse=True)
            
            if expenses:
                for i, cat in enumerate(expenses[:5]):
                    total = cat.get('total') or 0
                    stats_text += f"   {i+1}. {cat['name']}: {total:.2f} $\n"
            else:
                stats_text += "   No expenses found\n"
            
            # Income section
            stats_text += "\n💰 TOP INCOME:\n"
            incomes = [cat for cat in category_summary if cat['type'] == 'income' and cat.get('total') is not None and cat.get('total') > 0]
            incomes.sort(key=lambda x: x.get('total') or 0, reverse=True)
            
            if incomes:
                for i, cat in enumerate(incomes[:3]):
                    total = cat.get('total') or 0
                    stats_text += f"   {i+1}. {cat['name']}: {total:.2f} $\n"
            else:
                stats_text += "   No income found\n"
            
            # Add summary
            stats_text += "\n" + "="*30 + "\n"
            stats_text += "💡 QUICK ACTIONS:\n\n"
            stats_text += "• Double-click to edit transaction\n"
            stats_text += "• Right-click for context menu\n"
            stats_text += "• Use filters to analyze periods\n"
            stats_text += "• View charts for visual insights\n"
            
            self.stats_text.insert(1.0, stats_text)
            self.stats_text.config(state=tk.DISABLED)
            
        except Exception as e:
            # If any error, show help text with error details
            self.stats_text.config(state=tk.NORMAL)
            self.stats_text.delete(1.0, tk.END)
            error_text = f"📊 STATISTICS PANEL\n\nTemporary issue loading statistics.\n\nError details: {str(e)}\n\n"
            error_text += "💡 You can still:\n"
            error_text += "• Add new transactions\n"
            error_text += "• Edit existing transactions\n"
            error_text += "• Use filters and charts\n"
            error_text += "• Export/import data\n"
            self.stats_text.insert(1.0, error_text)
            self.stats_text.config(state=tk.DISABLED)
    
    # Event handlers
    def apply_filters(self):
        """Apply date and category filters"""
        self.load_transactions()
        self.update_summary()
        self.update_statistics()
    
    def reset_filters(self):
        """Reset all filters"""
        self.start_date_var.set((datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
        self.end_date_var.set(datetime.now().strftime('%Y-%m-%d'))
        self.category_var.set('All')
        self.apply_filters()
    
    def add_transaction(self):
        """Add new transaction"""
        def on_transaction_saved():
            self.load_data()
        
        TransactionForm(self.root, self.db_manager, callback=on_transaction_saved)
    
    def edit_transaction(self, event=None):
        """Edit selected transaction"""
        selection = self.transactions_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a transaction to edit")
            return
        
        item = selection[0]
        index = self.transactions_tree.index(item)
        
        if index < len(self.current_transactions):
            transaction = self.current_transactions[index]
            
            def on_transaction_saved():
                self.load_data()
            
            TransactionForm(self.root, self.db_manager, transaction=transaction, callback=on_transaction_saved)
    
    def delete_transaction(self):
        """Delete selected transaction"""
        selection = self.transactions_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a transaction to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this transaction?"):
            item = selection[0]
            index = self.transactions_tree.index(item)
            
            if index < len(self.current_transactions):
                transaction = self.current_transactions[index]
                try:
                    self.db_manager.delete_transaction(transaction['id'])
                    self.load_data()
                    messagebox.showinfo("Success", "Transaction deleted successfully")
                except Exception as e:
                    messagebox.showerror("Error", f"Error deleting transaction: {str(e)}")
    
    def duplicate_transaction(self):
        """Duplicate selected transaction"""
        selection = self.transactions_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a transaction to duplicate")
            return
        
        item = selection[0]
        index = self.transactions_tree.index(item)
        
        if index < len(self.current_transactions):
            transaction = self.current_transactions[index].copy()
            transaction.pop('id', None)  # Remove ID for new transaction
            
            def on_transaction_saved():
                self.load_data()
            
            TransactionForm(self.root, self.db_manager, transaction=transaction, callback=on_transaction_saved)
    
    def show_context_menu(self, event):
        """Show context menu on right click"""
        self.context_menu.post(event.x_root, event.y_root)
    
    def manage_categories(self):
        """Open categories management window"""
        def on_categories_changed():
            self.load_categories()
            self.load_transactions()
        
        CategoriesManager(self.root, self.db_manager, callback=on_categories_changed)
    
    def show_charts(self):
        """Show charts window"""
        ChartsWindow(self.root, self.db_manager)
    
    def export_excel(self):
        """Export data to Excel"""
        def do_export():
            try:
                filename = self.excel_manager.export_to_excel()
                messagebox.showinfo("Success", f"Data exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Error exporting data: {str(e)}")
        
        threading.Thread(target=do_export, daemon=True).start()
    
    def import_excel(self):
        """Import data from Excel"""
        def do_import():
            try:
                result = self.excel_manager.import_from_excel()
                self.load_data()
                messagebox.showinfo("Success", f"Imported {result['imported']} transactions")
            except Exception as e:
                messagebox.showerror("Error", f"Error importing data: {str(e)}")
        
        threading.Thread(target=do_import, daemon=True).start()
    
    def create_template(self):
        """Create Excel template"""
        try:
            filename = self.excel_manager.create_template()
            messagebox.showinfo("Success", f"Template created: {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Error creating template: {str(e)}")
    
    def run(self):
        """Run the application"""
        self.root.mainloop()
