"""
Module de commande de lunch/repas
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from datetime import datetime, date, timedelta
import csv
import uuid

class LunchOrderingFrame(ctk.CTkFrame):
    def __init__(self, parent, app_data, save_callback):
        super().__init__(parent, corner_radius=0)
        
        self.app_data = app_data
        self.save_callback = save_callback
        
        # Initialiser les données de menu si elles n'existent pas
        if "lunch_menus" not in self.app_data:
            self.app_data["lunch_menus"] = {}
        if "lunch_orders" not in self.app_data:
            self.app_data["lunch_orders"] = []
            
        # Configuration de la grille
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.create_widgets()
        self.refresh_display()
        
    def create_widgets(self):
        """Crée les widgets de l'interface"""
        # Titre
        title_label = ctk.CTkLabel(
            self, 
            text="🍽️ Commande de repas", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=20)
        
        # Frame gauche - Gestion
        self.management_frame = ctk.CTkFrame(self)
        self.management_frame.grid(row=1, column=0, padx=(20, 10), pady=20, sticky="nsew")
        self.management_frame.grid_columnconfigure(1, weight=1)
        
        # Onglets
        self.tabview = ctk.CTkTabview(self.management_frame)
        self.tabview.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        
        # Onglet gestion du menu
        self.tabview.add("Gérer menu")
        self.menu_tab = self.tabview.tab("Gérer menu")
        self.menu_tab.grid_columnconfigure(1, weight=1)
        self.setup_menu_tab()
        
        # Onglet commande
        self.tabview.add("Commander")
        self.order_tab = self.tabview.tab("Commander")
        self.order_tab.grid_columnconfigure(1, weight=1)
        self.setup_order_tab()
        
        # Onglet récapitulatif
        self.tabview.add("Récapitulatif")
        self.summary_tab = self.tabview.tab("Récapitulatif")
        self.summary_tab.grid_columnconfigure(1, weight=1)
        self.setup_summary_tab()
        
        # Frame droite - Affichage
        self.display_frame = ctk.CTkFrame(self)
        self.display_frame.grid(row=1, column=1, padx=(10, 20), pady=20, sticky="nsew")
        self.display_frame.grid_columnconfigure(0, weight=1)
        self.display_frame.grid_rowconfigure(1, weight=1)
        
        # Titre de l'affichage
        display_title = ctk.CTkLabel(
            self.display_frame,
            text="Menu de la semaine",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        display_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Zone d'affichage avec scrollbar
        self.display_scrollable = ctk.CTkScrollableFrame(self.display_frame)
        self.display_scrollable.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.display_scrollable.grid_columnconfigure(0, weight=1)
        
    def setup_menu_tab(self):
        """Configure l'onglet de gestion du menu"""
        # Titre
        menu_title = ctk.CTkLabel(
            self.menu_tab,
            text="Gérer le menu",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        menu_title.grid(row=0, column=0, padx=20, pady=20)
        
        # Sélection de la date
        date_label = ctk.CTkLabel(self.menu_tab, text="Date (JJ/MM/AAAA):")
        date_label.grid(row=1, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.menu_date_entry = ctk.CTkEntry(self.menu_tab)
        self.menu_date_entry.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
        
        # Bouton pour date aujourd'hui
        today_btn = ctk.CTkButton(
            self.menu_tab,
            text="Aujourd'hui",
            command=self.set_today_date,
            height=25,
            font=ctk.CTkFont(size=12)
        )
        today_btn.grid(row=3, column=0, padx=20, pady=5, sticky="w")
        
        # Plats disponibles
        dishes_label = ctk.CTkLabel(
            self.menu_tab,
            text="Plats du jour:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        dishes_label.grid(row=4, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Frame pour les plats
        self.dishes_frame = ctk.CTkScrollableFrame(self.menu_tab, height=200)
        self.dishes_frame.grid(row=5, column=0, padx=20, pady=10, sticky="ew")
        
        # Liste des plats pour ce menu
        self.menu_dishes = []
        
        # Bouton pour ajouter un plat
        add_dish_btn = ctk.CTkButton(
            self.menu_tab,
            text="+ Ajouter un plat",
            command=self.add_dish_to_menu,
            fg_color="green",
            hover_color="darkgreen"
        )
        add_dish_btn.grid(row=6, column=0, columnspan=2, padx=20, pady=10, sticky="ew")
        
        # Boutons de gestion
        menu_buttons_frame = ctk.CTkFrame(self.menu_tab, fg_color="transparent")
        menu_buttons_frame.grid(row=7, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        menu_buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        save_menu_btn = ctk.CTkButton(
            menu_buttons_frame,
            text="Sauvegarder menu",
            command=self.save_menu,
            fg_color="blue",
            hover_color="darkblue"
        )
        save_menu_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        load_menu_btn = ctk.CTkButton(
            menu_buttons_frame,
            text="Charger menu",
            command=self.load_menu,
            fg_color="orange",
            hover_color="darkorange"
        )
        load_menu_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
    def setup_order_tab(self):
        """Configure l'onglet de commande"""
        # Titre
        order_title = ctk.CTkLabel(
            self.order_tab,
            text="Passer une commande",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        order_title.grid(row=0, column=0, padx=20, pady=20)
        
        # Informations du client
        self.customer_name_entry = self.create_form_field(self.order_tab, "Nom:", 1)
        self.customer_email_entry = self.create_form_field(self.order_tab, "Email:", 2)
        
        # Sélection de la date de livraison
        delivery_label = ctk.CTkLabel(self.order_tab, text="Date de livraison:")
        delivery_label.grid(row=3, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.delivery_date_var = tk.StringVar()
        self.delivery_date_menu = ctk.CTkOptionMenu(
            self.order_tab,
            values=self.get_available_menu_dates(),
            variable=self.delivery_date_var,
            command=self.on_delivery_date_change
        )
        self.delivery_date_menu.grid(row=4, column=0, padx=20, pady=5, sticky="ew")
        
        # Sélection des plats
        dishes_selection_label = ctk.CTkLabel(
            self.order_tab,
            text="Sélectionner les plats:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        dishes_selection_label.grid(row=5, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Frame pour les plats disponibles
        self.order_dishes_frame = ctk.CTkScrollableFrame(self.order_tab, height=150)
        self.order_dishes_frame.grid(row=6, column=0, padx=20, pady=10, sticky="ew")
        
        # Variables pour les plats sélectionnés
        self.order_dish_vars = {}
        
        # Commentaires
        comments_label = ctk.CTkLabel(self.order_tab, text="Commentaires:")
        comments_label.grid(row=7, column=0, padx=20, pady=(20, 5), sticky="w")
        
        self.order_comments_text = ctk.CTkTextbox(self.order_tab, height=60)
        self.order_comments_text.grid(row=8, column=0, padx=20, pady=5, sticky="ew")
        
        # Bouton de commande
        place_order_btn = ctk.CTkButton(
            self.order_tab,
            text="Passer la commande",
            command=self.place_order,
            fg_color="green",
            hover_color="darkgreen"
        )
        place_order_btn.grid(row=9, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        
        # Actualiser les plats disponibles
        self.refresh_order_dishes()
        
    def setup_summary_tab(self):
        """Configure l'onglet de récapitulatif"""
        # Titre
        summary_title = ctk.CTkLabel(
            self.summary_tab,
            text="Récapitulatif des commandes",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        summary_title.grid(row=0, column=0, padx=20, pady=20)
        
        # Sélection de la date pour le récapitulatif
        summary_date_label = ctk.CTkLabel(self.summary_tab, text="Date:")
        summary_date_label.grid(row=1, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.summary_date_var = tk.StringVar()
        self.summary_date_menu = ctk.CTkOptionMenu(
            self.summary_tab,
            values=self.get_available_menu_dates(),
            variable=self.summary_date_var,
            command=self.refresh_summary
        )
        self.summary_date_menu.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
        
        # Frame pour le récapitulatif
        self.summary_display_frame = ctk.CTkScrollableFrame(self.summary_tab, height=200)
        self.summary_display_frame.grid(row=3, column=0, padx=20, pady=20, sticky="ew")
        
        # Boutons d'export
        export_buttons_frame = ctk.CTkFrame(self.summary_tab, fg_color="transparent")
        export_buttons_frame.grid(row=4, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        export_buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        export_csv_btn = ctk.CTkButton(
            export_buttons_frame,
            text="Export CSV",
            command=self.export_orders_csv,
            fg_color="orange",
            hover_color="darkorange"
        )
        export_csv_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        export_summary_btn = ctk.CTkButton(
            export_buttons_frame,
            text="Export récapitulatif",
            command=self.export_summary,
            fg_color="purple",
            hover_color="darkviolet"
        )
        export_summary_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
    def create_form_field(self, parent, label_text, row):
        """Crée un champ de formulaire avec label et entry"""
        label = ctk.CTkLabel(parent, text=label_text)
        label.grid(row=row, column=0, padx=(20, 10), pady=(10, 5), sticky="w")
        
        entry = ctk.CTkEntry(parent)
        entry.grid(row=row, column=1, padx=(10, 20), pady=5, sticky="ew")
        
        return entry
        
    def set_today_date(self):
        """Met la date d'aujourd'hui dans le champ"""
        today = date.today().strftime("%d/%m/%Y")
        self.menu_date_entry.delete(0, "end")
        self.menu_date_entry.insert(0, today)
        
    def add_dish_to_menu(self):
        """Ajoute un plat au menu du jour"""
        # Créer une popup pour saisir le plat
        popup = ctk.CTkToplevel(self)
        popup.title("Ajouter un plat")
        popup.geometry("400x300")
        popup.transient(self)
        popup.grab_set()
        
        # Titre
        title_label = ctk.CTkLabel(
            popup,
            text="Ajouter un plat au menu",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.pack(padx=20, pady=20)
        
        # Nom du plat
        name_label = ctk.CTkLabel(popup, text="Nom du plat:")
        name_label.pack(padx=20, pady=(0, 5), anchor="w")
        
        name_entry = ctk.CTkEntry(popup, width=300)
        name_entry.pack(padx=20, pady=(0, 10))
        
        # Description
        desc_label = ctk.CTkLabel(popup, text="Description:")
        desc_label.pack(padx=20, pady=(0, 5), anchor="w")
        
        desc_text = ctk.CTkTextbox(popup, width=300, height=80)
        desc_text.pack(padx=20, pady=(0, 10))
        
        # Prix
        price_label = ctk.CTkLabel(popup, text="Prix (€):")
        price_label.pack(padx=20, pady=(0, 5), anchor="w")
        
        price_entry = ctk.CTkEntry(popup, width=300)
        price_entry.pack(padx=20, pady=(0, 20))
        
        def add_dish():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Erreur", "Le nom du plat est obligatoire")
                return
                
            try:
                price = float(price_entry.get()) if price_entry.get().strip() else 0.0
            except ValueError:
                messagebox.showerror("Erreur", "Le prix doit être un nombre")
                return
                
            dish = {
                "id": str(uuid.uuid4()),
                "name": name,
                "description": desc_text.get("1.0", "end-1c").strip(),
                "price": price
            }
            
            self.menu_dishes.append(dish)
            self.refresh_menu_dishes()
            popup.destroy()
            
        # Bouton d'ajout
        add_btn = ctk.CTkButton(
            popup,
            text="Ajouter",
            command=add_dish,
            fg_color="green",
            hover_color="darkgreen"
        )
        add_btn.pack(padx=20, pady=10)
        
    def refresh_menu_dishes(self):
        """Actualise l'affichage des plats du menu"""
        # Effacer les widgets existants
        for widget in self.dishes_frame.winfo_children():
            widget.destroy()
            
        # Afficher les plats
        for i, dish in enumerate(self.menu_dishes):
            dish_frame = ctk.CTkFrame(self.dishes_frame)
            dish_frame.pack(fill="x", padx=10, pady=5)
            dish_frame.grid_columnconfigure(0, weight=1)
            
            # Nom et prix
            name_price_text = f"{dish['name']}"
            if dish.get('price', 0) > 0:
                name_price_text += f" - {dish['price']}€"
                
            name_label = ctk.CTkLabel(
                dish_frame,
                text=name_price_text,
                font=ctk.CTkFont(size=14, weight="bold")
            )
            name_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
            
            # Description
            if dish.get('description'):
                desc_label = ctk.CTkLabel(
                    dish_frame,
                    text=dish['description'],
                    font=ctk.CTkFont(size=12),
                    text_color="gray",
                    wraplength=250
                )
                desc_label.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")
                
            # Bouton supprimer
            remove_btn = ctk.CTkButton(
                dish_frame,
                text="✕",
                width=25,
                height=25,
                command=lambda d=dish: self.remove_dish_from_menu(d),
                fg_color="red",
                hover_color="darkred"
            )
            remove_btn.grid(row=0, column=1, rowspan=2, padx=10, pady=5)
            
    def remove_dish_from_menu(self, dish):
        """Supprime un plat du menu"""
        self.menu_dishes.remove(dish)
        self.refresh_menu_dishes()
        
    def save_menu(self):
        """Sauvegarde le menu pour une date"""
        date_str = self.menu_date_entry.get().strip()
        if not date_str:
            messagebox.showerror("Erreur", "Veuillez saisir une date")
            return
            
        # Validation du format de date
        try:
            datetime.strptime(date_str, "%d/%m/%Y")
        except ValueError:
            messagebox.showerror("Erreur", "Format de date invalide (utilisez JJ/MM/AAAA)")
            return
            
        if not self.menu_dishes:
            messagebox.showerror("Erreur", "Veuillez ajouter au moins un plat")
            return
            
        # Sauvegarder le menu
        self.app_data["lunch_menus"][date_str] = self.menu_dishes.copy()
        self.save_callback()
        
        messagebox.showinfo("Succès", f"Menu sauvegardé pour le {date_str}")
        self.refresh_display()
        self.refresh_order_dates()
        
    def load_menu(self):
        """Charge le menu pour une date"""
        date_str = self.menu_date_entry.get().strip()
        if not date_str:
            messagebox.showerror("Erreur", "Veuillez saisir une date")
            return
            
        if date_str in self.app_data["lunch_menus"]:
            self.menu_dishes = self.app_data["lunch_menus"][date_str].copy()
            self.refresh_menu_dishes()
            messagebox.showinfo("Succès", f"Menu chargé pour le {date_str}")
        else:
            messagebox.showwarning("Attention", f"Aucun menu trouvé pour le {date_str}")
            
    def get_available_menu_dates(self):
        """Retourne la liste des dates avec menu disponible"""
        dates = list(self.app_data["lunch_menus"].keys())
        return sorted(dates) if dates else ["Aucun menu disponible"]
        
    def refresh_order_dates(self):
        """Actualise les dates disponibles pour commande"""
        dates = self.get_available_menu_dates()
        self.delivery_date_menu.configure(values=dates)
        self.summary_date_menu.configure(values=dates)
        
        if dates and dates[0] != "Aucun menu disponible":
            self.delivery_date_var.set(dates[0])
            self.summary_date_var.set(dates[0])
            self.refresh_order_dishes()
            
    def on_delivery_date_change(self, value):
        """Gère le changement de date de livraison"""
        self.refresh_order_dishes()
        
    def refresh_order_dishes(self):
        """Actualise les plats disponibles pour commande"""
        # Effacer les widgets existants
        for widget in self.order_dishes_frame.winfo_children():
            widget.destroy()
            
        self.order_dish_vars = {}
        
        # Obtenir le menu pour la date sélectionnée
        selected_date = self.delivery_date_var.get()
        if not selected_date or selected_date == "Aucun menu disponible":
            no_menu_label = ctk.CTkLabel(
                self.order_dishes_frame,
                text="Aucun menu disponible",
                font=ctk.CTkFont(size=12, slant="italic")
            )
            no_menu_label.pack(padx=10, pady=10)
            return
            
        menu_dishes = self.app_data["lunch_menus"].get(selected_date, [])
        if not menu_dishes:
            no_dishes_label = ctk.CTkLabel(
                self.order_dishes_frame,
                text="Aucun plat disponible pour cette date",
                font=ctk.CTkFont(size=12, slant="italic")
            )
            no_dishes_label.pack(padx=10, pady=10)
            return
            
        # Afficher les plats avec checkboxes
        for dish in menu_dishes:
            var = tk.BooleanVar()
            self.order_dish_vars[dish["id"]] = var
            
            dish_text = dish["name"]
            if dish.get("price", 0) > 0:
                dish_text += f" - {dish['price']}€"
            if dish.get("description"):
                dish_text += f"\n{dish['description']}"
                
            checkbox = ctk.CTkCheckBox(
                self.order_dishes_frame,
                text=dish_text,
                variable=var
            )
            checkbox.pack(padx=10, pady=5, anchor="w")
            
    def place_order(self):
        """Passe une commande"""
        # Validation
        name = self.customer_name_entry.get().strip()
        if not name:
            messagebox.showerror("Erreur", "Le nom est obligatoire")
            return
            
        email = self.customer_email_entry.get().strip()
        if not email:
            messagebox.showerror("Erreur", "L'email est obligatoire")
            return
            
        delivery_date = self.delivery_date_var.get()
        if not delivery_date or delivery_date == "Aucun menu disponible":
            messagebox.showerror("Erreur", "Veuillez sélectionner une date de livraison")
            return
            
        # Vérifier qu'au moins un plat est sélectionné
        selected_dishes = []
        menu_dishes = self.app_data["lunch_menus"].get(delivery_date, [])
        
        for dish in menu_dishes:
            var = self.order_dish_vars.get(dish["id"])
            if var and var.get():
                selected_dishes.append(dish)
                
        if not selected_dishes:
            messagebox.showerror("Erreur", "Veuillez sélectionner au moins un plat")
            return
            
        # Créer la commande
        order = {
            "id": str(uuid.uuid4()),
            "customer_name": name,
            "customer_email": email,
            "delivery_date": delivery_date,
            "dishes": selected_dishes,
            "comments": self.order_comments_text.get("1.0", "end-1c").strip(),
            "order_date": datetime.now().isoformat(),
            "total_price": sum(dish.get("price", 0) for dish in selected_dishes)
        }
        
        self.app_data["lunch_orders"].append(order)
        self.save_callback()
        
        # Afficher un récapitulatif
        dishes_list = ", ".join([dish["name"] for dish in selected_dishes])
        total_price = order["total_price"]
        
        messagebox.showinfo(
            "Commande confirmée",
            f"Commande passée avec succès!\n\n"
            f"Client: {name}\n"
            f"Date de livraison: {delivery_date}\n"
            f"Plats: {dishes_list}\n"
            f"Total: {total_price}€"
        )
        
        # Effacer le formulaire
        self.customer_name_entry.delete(0, "end")
        self.customer_email_entry.delete(0, "end")
        self.order_comments_text.delete("1.0", "end")
        
        # Décocher tous les plats
        for var in self.order_dish_vars.values():
            var.set(False)
            
    def refresh_summary(self, selected_date=None):
        """Actualise le récapitulatif des commandes"""
        if not selected_date:
            selected_date = self.summary_date_var.get()
            
        # Effacer les widgets existants
        for widget in self.summary_display_frame.winfo_children():
            widget.destroy()
            
        if not selected_date or selected_date == "Aucun menu disponible":
            no_data_label = ctk.CTkLabel(
                self.summary_display_frame,
                text="Sélectionnez une date",
                font=ctk.CTkFont(size=12, slant="italic")
            )
            no_data_label.pack(padx=10, pady=10)
            return
            
        # Filtrer les commandes pour cette date
        orders_for_date = [
            order for order in self.app_data["lunch_orders"]
            if order["delivery_date"] == selected_date
        ]
        
        if not orders_for_date:
            no_orders_label = ctk.CTkLabel(
                self.summary_display_frame,
                text="Aucune commande pour cette date",
                font=ctk.CTkFont(size=12, slant="italic")
            )
            no_orders_label.pack(padx=10, pady=10)
            return
            
        # Statistiques générales
        stats_frame = ctk.CTkFrame(self.summary_display_frame)
        stats_frame.pack(fill="x", padx=10, pady=10)
        
        total_orders = len(orders_for_date)
        total_revenue = sum(order.get("total_price", 0) for order in orders_for_date)
        
        stats_text = f"📊 Récapitulatif du {selected_date}\n"
        stats_text += f"Nombre de commandes: {total_orders}\n"
        stats_text += f"Chiffre d'affaires: {total_revenue:.2f}€"
        
        stats_label = ctk.CTkLabel(
            stats_frame,
            text=stats_text,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        stats_label.pack(padx=15, pady=15)
        
        # Récapitulatif par plat
        dish_summary = {}
        for order in orders_for_date:
            for dish in order["dishes"]:
                dish_name = dish["name"]
                if dish_name in dish_summary:
                    dish_summary[dish_name]["quantity"] += 1
                    dish_summary[dish_name]["revenue"] += dish.get("price", 0)
                else:
                    dish_summary[dish_name] = {
                        "quantity": 1,
                        "revenue": dish.get("price", 0)
                    }
                    
        if dish_summary:
            dishes_frame = ctk.CTkFrame(self.summary_display_frame)
            dishes_frame.pack(fill="x", padx=10, pady=10)
            
            dishes_title = ctk.CTkLabel(
                dishes_frame,
                text="Récapitulatif par plat:",
                font=ctk.CTkFont(size=14, weight="bold")
            )
            dishes_title.pack(padx=15, pady=(15, 10))
            
            for dish_name, data in sorted(dish_summary.items()):
                dish_text = f"• {dish_name}: {data['quantity']} commande(s) - {data['revenue']:.2f}€"
                dish_label = ctk.CTkLabel(
                    dishes_frame,
                    text=dish_text,
                    font=ctk.CTkFont(size=12)
                )
                dish_label.pack(padx=25, pady=2, anchor="w")
                
        # Liste des commandes
        orders_frame = ctk.CTkFrame(self.summary_display_frame)
        orders_frame.pack(fill="x", padx=10, pady=10)
        
        orders_title = ctk.CTkLabel(
            orders_frame,
            text="Détail des commandes:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        orders_title.pack(padx=15, pady=(15, 10))
        
        for i, order in enumerate(orders_for_date):
            order_frame = ctk.CTkFrame(orders_frame)
            order_frame.pack(fill="x", padx=15, pady=5)
            
            customer_text = f"{i+1}. {order['customer_name']} ({order['customer_email']})"
            customer_label = ctk.CTkLabel(
                order_frame,
                text=customer_text,
                font=ctk.CTkFont(size=12, weight="bold")
            )
            customer_label.pack(padx=10, pady=(10, 5), anchor="w")
            
            dishes_text = "Plats: " + ", ".join([dish["name"] for dish in order["dishes"]])
            dishes_label = ctk.CTkLabel(
                order_frame,
                text=dishes_text,
                font=ctk.CTkFont(size=11)
            )
            dishes_label.pack(padx=10, pady=2, anchor="w")
            
            total_text = f"Total: {order.get('total_price', 0):.2f}€"
            total_label = ctk.CTkLabel(
                order_frame,
                text=total_text,
                font=ctk.CTkFont(size=11),
                text_color="green"
            )
            total_label.pack(padx=10, pady=(2, 10), anchor="w")
            
    def export_orders_csv(self):
        """Exporte les commandes en CSV"""
        selected_date = self.summary_date_var.get()
        if not selected_date or selected_date == "Aucun menu disponible":
            messagebox.showerror("Erreur", "Sélectionnez une date")
            return
            
        orders_for_date = [
            order for order in self.app_data["lunch_orders"]
            if order["delivery_date"] == selected_date
        ]
        
        if not orders_for_date:
            messagebox.showinfo("Information", "Aucune commande à exporter")
            return
            
        filename = filedialog.asksaveasfilename(
            title="Exporter les commandes",
            defaultextension=".csv",
            filetypes=[("Fichiers CSV", "*.csv")],
            initialname=f"commandes_{selected_date.replace('/', '_')}.csv"
        )
        
        if not filename:
            return
            
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                
                # En-têtes
                writer.writerow([
                    "Nom client", "Email", "Plats", "Commentaires", "Total (€)", "Date commande"
                ])
                
                # Données
                for order in orders_for_date:
                    dishes_list = ", ".join([dish["name"] for dish in order["dishes"]])
                    order_date = ""
                    if order.get("order_date"):
                        try:
                            order_date = datetime.fromisoformat(order["order_date"]).strftime('%d/%m/%Y %H:%M')
                        except:
                            order_date = order["order_date"]
                            
                    writer.writerow([
                        order["customer_name"],
                        order["customer_email"],
                        dishes_list,
                        order.get("comments", ""),
                        order.get("total_price", 0),
                        order_date
                    ])
                    
            messagebox.showinfo("Succès", f"Export réussi vers {filename}")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {e}")
            
    def export_summary(self):
        """Exporte le récapitulatif"""
        selected_date = self.summary_date_var.get()
        if not selected_date or selected_date == "Aucun menu disponible":
            messagebox.showerror("Erreur", "Sélectionnez une date")
            return
            
        orders_for_date = [
            order for order in self.app_data["lunch_orders"]
            if order["delivery_date"] == selected_date
        ]
        
        if not orders_for_date:
            messagebox.showinfo("Information", "Aucune commande à exporter")
            return
            
        filename = filedialog.asksaveasfilename(
            title="Exporter le récapitulatif",
            defaultextension=".csv",
            filetypes=[("Fichiers CSV", "*.csv")],
            initialname=f"recapitulatif_{selected_date.replace('/', '_')}.csv"
        )
        
        if not filename:
            return
            
        try:
            # Calculer le récapitulatif par plat
            dish_summary = {}
            for order in orders_for_date:
                for dish in order["dishes"]:
                    dish_name = dish["name"]
                    if dish_name in dish_summary:
                        dish_summary[dish_name]["quantity"] += 1
                        dish_summary[dish_name]["revenue"] += dish.get("price", 0)
                    else:
                        dish_summary[dish_name] = {
                            "quantity": 1,
                            "revenue": dish.get("price", 0)
                        }
                        
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                
                # En-tête du récapitulatif
                writer.writerow([f"Récapitulatif du {selected_date}"])
                writer.writerow([])
                
                # Statistiques générales
                total_orders = len(orders_for_date)
                total_revenue = sum(order.get("total_price", 0) for order in orders_for_date)
                
                writer.writerow(["Statistiques générales"])
                writer.writerow(["Nombre de commandes", total_orders])
                writer.writerow(["Chiffre d'affaires (€)", total_revenue])
                writer.writerow([])
                
                # Récapitulatif par plat
                writer.writerow(["Récapitulatif par plat"])
                writer.writerow(["Plat", "Quantité", "Chiffre d'affaires (€)"])
                
                for dish_name, data in sorted(dish_summary.items()):
                    writer.writerow([dish_name, data["quantity"], data["revenue"]])
                    
            messagebox.showinfo("Succès", f"Récapitulatif exporté vers {filename}")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {e}")
            
    def refresh_display(self):
        """Actualise l'affichage principal"""
        # Effacer les widgets existants
        for widget in self.display_scrollable.winfo_children():
            widget.destroy()
            
        # Afficher les menus disponibles
        if not self.app_data["lunch_menus"]:
            no_menu_label = ctk.CTkLabel(
                self.display_scrollable,
                text="Aucun menu créé",
                font=ctk.CTkFont(size=14, slant="italic")
            )
            no_menu_label.grid(row=0, column=0, padx=20, pady=20)
        else:
            # Trier les dates
            sorted_dates = sorted(self.app_data["lunch_menus"].keys(), 
                                key=lambda x: datetime.strptime(x, "%d/%m/%Y"))
                                
            for i, date_str in enumerate(sorted_dates):
                menu = self.app_data["lunch_menus"][date_str]
                self.create_menu_display(date_str, menu, i)
                
        # Actualiser les dates disponibles
        self.refresh_order_dates()
        
    def create_menu_display(self, date_str, menu, index):
        """Crée l'affichage d'un menu"""
        menu_frame = ctk.CTkFrame(self.display_scrollable)
        menu_frame.grid(row=index, column=0, padx=10, pady=5, sticky="ew")
        menu_frame.grid_columnconfigure(0, weight=1)
        
        # Date
        date_label = ctk.CTkLabel(
            menu_frame,
            text=f"📅 {date_str}",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        date_label.grid(row=0, column=0, padx=15, pady=(15, 10), sticky="w")
        
        # Plats
        for j, dish in enumerate(menu):
            dish_text = f"• {dish['name']}"
            if dish.get('price', 0) > 0:
                dish_text += f" - {dish['price']}€"
                
            dish_label = ctk.CTkLabel(
                menu_frame,
                text=dish_text,
                font=ctk.CTkFont(size=12)
            )
            dish_label.grid(row=j+1, column=0, padx=25, pady=2, sticky="w")
            
            if dish.get('description'):
                desc_label = ctk.CTkLabel(
                    menu_frame,
                    text=f"  {dish['description']}",
                    font=ctk.CTkFont(size=10),
                    text_color="gray"
                )
                desc_label.grid(row=j+1, column=0, padx=35, pady=(0, 5), sticky="w")
                
        # Nombre de commandes pour cette date
        orders_count = len([
            order for order in self.app_data["lunch_orders"]
            if order["delivery_date"] == date_str
        ])
        
        if orders_count > 0:
            orders_label = ctk.CTkLabel(
                menu_frame,
                text=f"📋 {orders_count} commande(s)",
                font=ctk.CTkFont(size=11),
                text_color="green"
            )
            orders_label.grid(row=len(menu)+1, column=0, padx=15, pady=(10, 15), sticky="w")
