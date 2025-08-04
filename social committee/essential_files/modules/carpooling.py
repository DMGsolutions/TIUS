"""
Module de covoiturage entre collègues
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime, date
import csv
import uuid

class CarpoolingFrame(ctk.CTkFrame):
    def __init__(self, parent, app_data, save_callback):
        super().__init__(parent, corner_radius=0)
        
        self.app_data = app_data
        self.save_callback = save_callback
        
        # Initialiser les données de covoiturage si elles n'existent pas
        if "carpools" not in self.app_data:
            self.app_data["carpools"] = []
            
        # Configuration de la grille
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.create_widgets()
        self.refresh_carpools_list()
        
    def create_widgets(self):
        """Crée les widgets de l'interface"""
        # Titre
        title_label = ctk.CTkLabel(
            self, 
            text="🚗 Covoiturage", 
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
        
        # Onglet offrir un trajet
        self.tabview.add("Offrir trajet")
        self.offer_tab = self.tabview.tab("Offrir trajet")
        self.offer_tab.grid_columnconfigure(1, weight=1)
        self.setup_offer_tab()
        
        # Onglet rechercher un trajet
        self.tabview.add("Rechercher trajet")
        self.search_tab = self.tabview.tab("Rechercher trajet")
        self.search_tab.grid_columnconfigure(1, weight=1)
        self.setup_search_tab()
        
        # Onglet carte
        self.tabview.add("Carte")
        self.map_tab = self.tabview.tab("Carte")
        self.map_tab.grid_columnconfigure(1, weight=1)
        self.setup_map_tab()
        
        # Frame droite - Liste des trajets
        self.carpools_frame = ctk.CTkFrame(self)
        self.carpools_frame.grid(row=1, column=1, padx=(10, 20), pady=20, sticky="nsew")
        self.carpools_frame.grid_columnconfigure(0, weight=1)
        self.carpools_frame.grid_rowconfigure(2, weight=1)
        
        # Titre et filtres
        carpools_title = ctk.CTkLabel(
            self.carpools_frame,
            text="Trajets disponibles",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        carpools_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Filtres
        filters_frame = ctk.CTkFrame(self.carpools_frame, fg_color="transparent")
        filters_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        filters_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        # Filtre par jour
        day_label = ctk.CTkLabel(filters_frame, text="Jour:")
        day_label.grid(row=0, column=0, padx=(0, 5), pady=5, sticky="w")
        
        self.filter_day_var = tk.StringVar(value="Tous")
        day_filter = ctk.CTkOptionMenu(
            filters_frame,
            values=["Tous", "Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"],
            variable=self.filter_day_var,
            command=self.apply_filters,
            width=100
        )
        day_filter.grid(row=1, column=0, padx=(0, 5), pady=5, sticky="ew")
        
        # Filtre par direction
        direction_label = ctk.CTkLabel(filters_frame, text="Direction:")
        direction_label.grid(row=0, column=1, padx=5, pady=5, sticky="w")
        
        self.filter_direction_var = tk.StringVar(value="Toutes")
        direction_filter = ctk.CTkOptionMenu(
            filters_frame,
            values=["Toutes", "Domicile → Bureau", "Bureau → Domicile"],
            variable=self.filter_direction_var,
            command=self.apply_filters,
            width=150
        )
        direction_filter.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        
        # Filtre par type
        type_label = ctk.CTkLabel(filters_frame, text="Type:")
        type_label.grid(row=0, column=2, padx=(5, 0), pady=5, sticky="w")
        
        self.filter_type_var = tk.StringVar(value="Tous")
        type_filter = ctk.CTkOptionMenu(
            filters_frame,
            values=["Tous", "Offre", "Recherche"],
            variable=self.filter_type_var,
            command=self.apply_filters,
            width=100
        )
        type_filter.grid(row=1, column=2, padx=(5, 0), pady=5, sticky="ew")
        
        # Zone de liste avec scrollbar
        self.carpools_scrollable = ctk.CTkScrollableFrame(self.carpools_frame)
        self.carpools_scrollable.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")
        self.carpools_scrollable.grid_columnconfigure(0, weight=1)
        
    def setup_offer_tab(self):
        """Configure l'onglet d'offre de trajet"""
        # Titre
        offer_title = ctk.CTkLabel(
            self.offer_tab,
            text="Offrir un trajet",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        offer_title.grid(row=0, column=0, padx=20, pady=20)
        
        # Informations du conducteur
        self.driver_name_entry = self.create_form_field(self.offer_tab, "Nom du conducteur:", 1)
        self.driver_phone_entry = self.create_form_field(self.offer_tab, "Téléphone:", 2)
        self.driver_email_entry = self.create_form_field(self.offer_tab, "Email:", 3)
        
        # Informations du trajet
        self.departure_entry = self.create_form_field(self.offer_tab, "Point de départ:", 4)
        self.destination_entry = self.create_form_field(self.offer_tab, "Destination:", 5)
        
        # Direction
        direction_label = ctk.CTkLabel(self.offer_tab, text="Direction:")
        direction_label.grid(row=6, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.direction_var = tk.StringVar(value="Domicile → Bureau")
        direction_menu = ctk.CTkOptionMenu(
            self.offer_tab,
            values=["Domicile → Bureau", "Bureau → Domicile"],
            variable=self.direction_var
        )
        direction_menu.grid(row=7, column=0, padx=20, pady=5, sticky="ew")
        
        # Jours de la semaine
        days_label = ctk.CTkLabel(
            self.offer_tab,
            text="Jours disponibles:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        days_label.grid(row=8, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Frame pour les checkboxes des jours
        self.days_frame = ctk.CTkFrame(self.offer_tab, fg_color="transparent")
        self.days_frame.grid(row=9, column=0, padx=20, pady=10, sticky="ew")
        self.days_frame.grid_columnconfigure((0, 1), weight=1)
        
        # Variables pour les jours
        self.day_vars = {}
        days = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
        
        for i, day in enumerate(days):
            var = tk.BooleanVar()
            self.day_vars[day] = var
            
            checkbox = ctk.CTkCheckBox(
                self.days_frame,
                text=day,
                variable=var
            )
            checkbox.grid(row=i//2, column=i%2, padx=10, pady=5, sticky="w")
            
        # Horaires
        self.departure_time_entry = self.create_form_field(self.offer_tab, "Heure de départ:", 10)
        self.available_seats_entry = self.create_form_field(self.offer_tab, "Places disponibles:", 11)
        
        # Prix par personne (optionnel)
        self.price_entry = self.create_form_field(self.offer_tab, "Prix par personne (€, optionnel):", 12)
        
        # Commentaires et bouton d'offre
        comments_label = ctk.CTkLabel(self.offer_tab, text="Commentaires:")
        comments_label.grid(row=13, column=0, padx=20, pady=(10, 5), sticky="w")
        
        # Frame pour contenir les commentaires et le bouton côte à côte
        comments_button_frame = ctk.CTkFrame(self.offer_tab, fg_color="transparent")
        comments_button_frame.grid(row=14, column=0, columnspan=2, padx=20, pady=5, sticky="ew")
        comments_button_frame.grid_columnconfigure(0, weight=3)  # La zone de commentaire prend plus d'espace
        comments_button_frame.grid_columnconfigure(1, weight=1)  # Le bouton prend moins d'espace
        
        # Zone de commentaires
        self.offer_comments_text = ctk.CTkTextbox(comments_button_frame, height=60)
        self.offer_comments_text.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="ew")
        
        # Bouton d'offre
        offer_btn = ctk.CTkButton(
            comments_button_frame,
            text="Publier\nl'offre",
            command=self.publish_offer,
            fg_color="green",
            hover_color="darkgreen",
            height=60
        )
        offer_btn.grid(row=0, column=1, padx=(10, 0), pady=0, sticky="nsew")
        
    def setup_search_tab(self):
        """Configure l'onglet de recherche de trajet"""
        # Titre
        search_title = ctk.CTkLabel(
            self.search_tab,
            text="Rechercher un trajet",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        search_title.grid(row=0, column=0, padx=20, pady=20)
        
        # Informations du passager
        self.passenger_name_entry = self.create_form_field(self.search_tab, "Nom du passager:", 1)
        self.passenger_phone_entry = self.create_form_field(self.search_tab, "Téléphone:", 2)
        self.passenger_email_entry = self.create_form_field(self.search_tab, "Email:", 3)
        
        # Trajet recherché
        self.search_departure_entry = self.create_form_field(self.search_tab, "Point de départ souhaité:", 4)
        self.search_destination_entry = self.create_form_field(self.search_tab, "Destination souhaitée:", 5)
        
        # Direction recherchée
        search_direction_label = ctk.CTkLabel(self.search_tab, text="Direction:")
        search_direction_label.grid(row=6, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.search_direction_var = tk.StringVar(value="Domicile → Bureau")
        search_direction_menu = ctk.CTkOptionMenu(
            self.search_tab,
            values=["Domicile → Bureau", "Bureau → Domicile"],
            variable=self.search_direction_var
        )
        search_direction_menu.grid(row=7, column=0, padx=20, pady=5, sticky="ew")
        
        # Jours souhaités
        search_days_label = ctk.CTkLabel(
            self.search_tab,
            text="Jours souhaités:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        search_days_label.grid(row=8, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Frame pour les checkboxes des jours
        self.search_days_frame = ctk.CTkFrame(self.search_tab, fg_color="transparent")
        self.search_days_frame.grid(row=9, column=0, padx=20, pady=10, sticky="ew")
        self.search_days_frame.grid_columnconfigure((0, 1), weight=1)
        
        # Variables pour les jours recherchés
        self.search_day_vars = {}
        days = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
        
        for i, day in enumerate(days):
            var = tk.BooleanVar()
            self.search_day_vars[day] = var
            
            checkbox = ctk.CTkCheckBox(
                self.search_days_frame,
                text=day,
                variable=var
            )
            checkbox.grid(row=i//2, column=i%2, padx=10, pady=5, sticky="w")
            
        # Horaires préférés
        self.preferred_time_entry = self.create_form_field(self.search_tab, "Heure préférée:", 10)
        
        # Commentaires et bouton de recherche
        search_comments_label = ctk.CTkLabel(self.search_tab, text="Commentaires:")
        search_comments_label.grid(row=11, column=0, padx=20, pady=(10, 5), sticky="w")
        
        # Frame pour contenir les commentaires et le bouton côte à côte
        search_comments_button_frame = ctk.CTkFrame(self.search_tab, fg_color="transparent")
        search_comments_button_frame.grid(row=12, column=0, columnspan=2, padx=20, pady=5, sticky="ew")
        search_comments_button_frame.grid_columnconfigure(0, weight=3)  # La zone de commentaire prend plus d'espace
        search_comments_button_frame.grid_columnconfigure(1, weight=1)  # Le bouton prend moins d'espace
        
        # Zone de commentaires
        self.search_comments_text = ctk.CTkTextbox(search_comments_button_frame, height=60)
        self.search_comments_text.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="ew")
        
        # Bouton de recherche
        search_btn = ctk.CTkButton(
            search_comments_button_frame,
            text="Publier la\nrecherche",
            command=self.publish_search,
            fg_color="blue",
            hover_color="darkblue",
            height=60
        )
        search_btn.grid(row=0, column=1, padx=(10, 0), pady=0, sticky="nsew")
        
    def setup_map_tab(self):
        """Configure l'onglet carte (simplifié)"""
        # Titre
        map_title = ctk.CTkLabel(
            self.map_tab,
            text="Carte des trajets",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        map_title.pack(padx=20, pady=20)
        
        # Zone de carte simplifiée
        map_frame = ctk.CTkFrame(self.map_tab)
        map_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Simulation d'une carte avec des points
        map_text = """
        🗺️ CARTE SIMPLIFIÉE DES TRAJETS
        
        Cette zone représenterait une carte interactive
        avec les points de départ et d'arrivée des trajets.
        
        Légende:
        🏠 Points de départ (domicile)
        🏢 Points d'arrivée (bureau)
        🚗 Trajets actifs
        🔍 Recherches de trajets
        
        Fonctionnalités futures:
        • Affichage des trajets sur une vraie carte
        • Calcul d'itinéraires optimisés
        • Géolocalisation des points
        • Matching automatique conducteur/passager
        """
        
        map_label = ctk.CTkLabel(
            map_frame,
            text=map_text,
            font=ctk.CTkFont(size=12),
            justify="left"
        )
        map_label.pack(padx=20, pady=20)
        
        # Statistiques des trajets
        stats_frame = ctk.CTkFrame(map_frame)
        stats_frame.pack(fill="x", padx=20, pady=20)
        
        self.stats_label = ctk.CTkLabel(
            stats_frame,
            text="Chargement des statistiques...",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.stats_label.pack(padx=15, pady=15)
        
        self.update_stats()
        
    def create_form_field(self, parent, label_text, row):
        """Crée un champ de formulaire avec label et entry"""
        label = ctk.CTkLabel(parent, text=label_text)
        label.grid(row=row, column=0, padx=(20, 10), pady=(10, 5), sticky="w")
        
        entry = ctk.CTkEntry(parent)
        entry.grid(row=row, column=1, padx=(10, 20), pady=5, sticky="ew")
        
        return entry
        
    def publish_offer(self):
        """Publie une offre de trajet"""
        # Validation
        driver_name = self.driver_name_entry.get().strip()
        if not driver_name:
            messagebox.showerror("Erreur", "Le nom du conducteur est obligatoire")
            return
            
        phone = self.driver_phone_entry.get().strip()
        if not phone:
            messagebox.showerror("Erreur", "Le téléphone est obligatoire")
            return
            
        departure = self.departure_entry.get().strip()
        if not departure:
            messagebox.showerror("Erreur", "Le point de départ est obligatoire")
            return
            
        destination = self.destination_entry.get().strip()
        if not destination:
            messagebox.showerror("Erreur", "La destination est obligatoire")
            return
            
        # Vérifier qu'au moins un jour est sélectionné
        selected_days = [day for day, var in self.day_vars.items() if var.get()]
        if not selected_days:
            messagebox.showerror("Erreur", "Veuillez sélectionner au moins un jour")
            return
            
        # Validation des places
        seats_str = self.available_seats_entry.get().strip()
        try:
            seats = int(seats_str) if seats_str else 1
            if seats < 1:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Erreur", "Le nombre de places doit être un nombre entier positif")
            return
            
        # Validation du prix
        price_str = self.price_entry.get().strip()
        try:
            price = float(price_str) if price_str else None
        except ValueError:
            messagebox.showerror("Erreur", "Le prix doit être un nombre")
            return
            
        # Créer l'offre
        offer = {
            "id": str(uuid.uuid4()),
            "type": "offer",
            "driver_name": driver_name,
            "phone": phone,
            "email": self.driver_email_entry.get().strip(),
            "departure": departure,
            "destination": destination,
            "direction": self.direction_var.get(),
            "days": selected_days,
            "departure_time": self.departure_time_entry.get().strip(),
            "available_seats": seats,
            "price": price,
            "comments": self.offer_comments_text.get("1.0", "end-1c").strip(),
            "created_at": datetime.now().isoformat(),
            "passengers": []
        }
        
        self.app_data["carpools"].append(offer)
        self.save_callback()
        
        messagebox.showinfo("Succès", "Offre de trajet publiée avec succès!")
        self.clear_offer_form()
        self.refresh_carpools_list()
        self.update_stats()
        
    def publish_search(self):
        """Publie une recherche de trajet"""
        # Validation
        passenger_name = self.passenger_name_entry.get().strip()
        if not passenger_name:
            messagebox.showerror("Erreur", "Le nom du passager est obligatoire")
            return
            
        phone = self.passenger_phone_entry.get().strip()
        if not phone:
            messagebox.showerror("Erreur", "Le téléphone est obligatoire")
            return
            
        departure = self.search_departure_entry.get().strip()
        if not departure:
            messagebox.showerror("Erreur", "Le point de départ est obligatoire")
            return
            
        destination = self.search_destination_entry.get().strip()
        if not destination:
            messagebox.showerror("Erreur", "La destination est obligatoire")
            return
            
        # Vérifier qu'au moins un jour est sélectionné
        selected_days = [day for day, var in self.search_day_vars.items() if var.get()]
        if not selected_days:
            messagebox.showerror("Erreur", "Veuillez sélectionner au moins un jour")
            return
            
        # Créer la recherche
        search = {
            "id": str(uuid.uuid4()),
            "type": "search",
            "passenger_name": passenger_name,
            "phone": phone,
            "email": self.passenger_email_entry.get().strip(),
            "departure": departure,
            "destination": destination,
            "direction": self.search_direction_var.get(),
            "days": selected_days,
            "preferred_time": self.preferred_time_entry.get().strip(),
            "comments": self.search_comments_text.get("1.0", "end-1c").strip(),
            "created_at": datetime.now().isoformat()
        }
        
        self.app_data["carpools"].append(search)
        self.save_callback()
        
        messagebox.showinfo("Succès", "Recherche de trajet publiée avec succès!")
        self.clear_search_form()
        self.refresh_carpools_list()
        self.update_stats()
        
    def clear_offer_form(self):
        """Efface le formulaire d'offre"""
        self.driver_name_entry.delete(0, "end")
        self.driver_phone_entry.delete(0, "end")
        self.driver_email_entry.delete(0, "end")
        self.departure_entry.delete(0, "end")
        self.destination_entry.delete(0, "end")
        self.departure_time_entry.delete(0, "end")
        self.available_seats_entry.delete(0, "end")
        self.price_entry.delete(0, "end")
        self.offer_comments_text.delete("1.0", "end")
        
        # Décocher tous les jours
        for var in self.day_vars.values():
            var.set(False)
            
    def clear_search_form(self):
        """Efface le formulaire de recherche"""
        self.passenger_name_entry.delete(0, "end")
        self.passenger_phone_entry.delete(0, "end")
        self.passenger_email_entry.delete(0, "end")
        self.search_departure_entry.delete(0, "end")
        self.search_destination_entry.delete(0, "end")
        self.preferred_time_entry.delete(0, "end")
        self.search_comments_text.delete("1.0", "end")
        
        # Décocher tous les jours
        for var in self.search_day_vars.values():
            var.set(False)
            
    def apply_filters(self, value=None):
        """Applique les filtres à la liste des trajets"""
        self.refresh_carpools_list()
        
    def refresh_carpools_list(self):
        """Rafraîchit la liste des trajets avec filtres"""
        # Effacer les widgets existants
        for widget in self.carpools_scrollable.winfo_children():
            widget.destroy()
            
        # Filtrer les trajets
        filtered_carpools = self.app_data["carpools"]
        
        # Filtre par jour
        if self.filter_day_var.get() != "Tous":
            filtered_carpools = [
                carpool for carpool in filtered_carpools
                if self.filter_day_var.get() in carpool.get("days", [])
            ]
            
        # Filtre par direction
        if self.filter_direction_var.get() != "Toutes":
            filtered_carpools = [
                carpool for carpool in filtered_carpools
                if carpool.get("direction") == self.filter_direction_var.get()
            ]
            
        # Filtre par type
        if self.filter_type_var.get() != "Tous":
            filter_type = "offer" if self.filter_type_var.get() == "Offre" else "search"
            filtered_carpools = [
                carpool for carpool in filtered_carpools
                if carpool.get("type") == filter_type
            ]
            
        # Afficher les trajets filtrés
        if not filtered_carpools:
            no_carpools_label = ctk.CTkLabel(
                self.carpools_scrollable,
                text="Aucun trajet trouvé avec ces filtres",
                font=ctk.CTkFont(size=14, slant="italic")
            )
            no_carpools_label.grid(row=0, column=0, padx=20, pady=20)
        else:
            for i, carpool in enumerate(filtered_carpools):
                self.create_carpool_widget(carpool, i)
                
    def create_carpool_widget(self, carpool, index):
        """Crée un widget pour afficher un trajet"""
        carpool_frame = ctk.CTkFrame(self.carpools_scrollable)
        carpool_frame.grid(row=index, column=0, padx=10, pady=5, sticky="ew")
        carpool_frame.grid_columnconfigure(0, weight=1)
        
        # Type de trajet (offre ou recherche)
        type_text = "🚗 OFFRE DE TRAJET" if carpool["type"] == "offer" else "🔍 RECHERCHE DE TRAJET"
        type_color = "green" if carpool["type"] == "offer" else "blue"
        
        type_label = ctk.CTkLabel(
            carpool_frame,
            text=type_text,
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=type_color
        )
        type_label.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="w")
        
        # Nom de la personne
        if carpool["type"] == "offer":
            person_name = carpool.get("driver_name", "Conducteur")
            person_text = f"👤 Conducteur: {person_name}"
        else:
            person_name = carpool.get("passenger_name", "Passager")
            person_text = f"👤 Passager: {person_name}"
            
        person_label = ctk.CTkLabel(
            carpool_frame,
            text=person_text,
            font=ctk.CTkFont(size=12, weight="bold")
        )
        person_label.grid(row=1, column=0, padx=15, pady=2, sticky="w")
        
        # Trajet
        departure = carpool.get("departure", "Non spécifié")
        destination = carpool.get("destination", "Non spécifié")
        route_text = f"📍 {departure} → {destination}"
        
        route_label = ctk.CTkLabel(
            carpool_frame,
            text=route_text,
            font=ctk.CTkFont(size=12)
        )
        route_label.grid(row=2, column=0, padx=15, pady=2, sticky="w")
        
        # Direction et jours
        direction = carpool.get("direction", "Non spécifiée")
        days = ", ".join(carpool.get("days", []))
        direction_days_text = f"🧭 {direction} • 📅 {days}"
        
        direction_label = ctk.CTkLabel(
            carpool_frame,
            text=direction_days_text,
            font=ctk.CTkFont(size=11)
        )
        direction_label.grid(row=3, column=0, padx=15, pady=2, sticky="w")
        
        # Horaires
        if carpool["type"] == "offer":
            time_text = f"🕒 Départ: {carpool.get('departure_time', 'Non spécifié')}"
            if carpool.get("available_seats"):
                time_text += f" • 👥 {carpool['available_seats']} place(s)"
            if carpool.get("price"):
                time_text += f" • 💰 {carpool['price']}€/personne"
        else:
            time_text = f"🕒 Heure préférée: {carpool.get('preferred_time', 'Flexible')}"
            
        time_label = ctk.CTkLabel(
            carpool_frame,
            text=time_text,
            font=ctk.CTkFont(size=11)
        )
        time_label.grid(row=4, column=0, padx=15, pady=2, sticky="w")
        
        # Contact
        phone = carpool.get("phone", "")
        email = carpool.get("email", "")
        contact_text = f"📞 {phone}"
        if email:
            contact_text += f" • 📧 {email}"
            
        contact_label = ctk.CTkLabel(
            carpool_frame,
            text=contact_text,
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        contact_label.grid(row=5, column=0, padx=15, pady=2, sticky="w")
        
        # Commentaires
        if carpool.get("comments"):
            comments_text = f"💬 {carpool['comments']}"
            comments_label = ctk.CTkLabel(
                carpool_frame,
                text=comments_text,
                font=ctk.CTkFont(size=10),
                text_color="gray",
                wraplength=400
            )
            comments_label.grid(row=6, column=0, padx=15, pady=2, sticky="w")
            
        # Date de création
        if carpool.get("created_at"):
            try:
                created_date = datetime.fromisoformat(carpool["created_at"])
                date_text = f"Publié le {created_date.strftime('%d/%m/%Y à %H:%M')}"
                date_label = ctk.CTkLabel(
                    carpool_frame,
                    text=date_text,
                    font=ctk.CTkFont(size=9),
                    text_color="gray"
                )
                date_label.grid(row=7, column=0, padx=15, pady=2, sticky="w")
            except:
                pass
                
        # Boutons d'action
        buttons_frame = ctk.CTkFrame(carpool_frame, fg_color="transparent")
        buttons_frame.grid(row=8, column=0, padx=15, pady=(5, 15), sticky="ew")
        buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        contact_btn = ctk.CTkButton(
            buttons_frame,
            text="Contacter",
            command=lambda c=carpool: self.contact_person(c),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="blue",
            hover_color="darkblue"
        )
        contact_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        delete_btn = ctk.CTkButton(
            buttons_frame,
            text="Supprimer",
            command=lambda c=carpool: self.delete_carpool(c),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="red",
            hover_color="darkred"
        )
        delete_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
    def contact_person(self, carpool):
        """Affiche les informations de contact"""
        person_name = carpool.get("driver_name" if carpool["type"] == "offer" else "passenger_name", "Personne")
        phone = carpool.get("phone", "Non spécifié")
        email = carpool.get("email", "Non spécifié")
        
        contact_info = f"Informations de contact:\n\n"
        contact_info += f"Nom: {person_name}\n"
        contact_info += f"Téléphone: {phone}\n"
        contact_info += f"Email: {email}\n\n"
        contact_info += f"Type: {'Offre de trajet' if carpool['type'] == 'offer' else 'Recherche de trajet'}\n"
        contact_info += f"Trajet: {carpool.get('departure', '')} → {carpool.get('destination', '')}"
        
        messagebox.showinfo("Contact", contact_info)
        
    def delete_carpool(self, carpool):
        """Supprime un trajet"""
        person_name = carpool.get("driver_name" if carpool["type"] == "offer" else "passenger_name", "cette personne")
        carpool_type = "l'offre" if carpool["type"] == "offer" else "la recherche"
        
        if messagebox.askyesno(
            "Confirmation", 
            f"Êtes-vous sûr de vouloir supprimer {carpool_type} de {person_name} ?"
        ):
            self.app_data["carpools"].remove(carpool)
            self.save_callback()
            self.refresh_carpools_list()
            self.update_stats()
            messagebox.showinfo("Succès", f"{carpool_type.capitalize()} supprimée")
            
    def update_stats(self):
        """Met à jour les statistiques"""
        total_carpools = len(self.app_data["carpools"])
        offers = len([c for c in self.app_data["carpools"] if c["type"] == "offer"])
        searches = len([c for c in self.app_data["carpools"] if c["type"] == "search"])
        
        # Calculer les places disponibles
        total_seats = sum(c.get("available_seats", 0) for c in self.app_data["carpools"] if c["type"] == "offer")
        
        # Directions populaires
        directions = {}
        for carpool in self.app_data["carpools"]:
            direction = carpool.get("direction", "Non spécifiée")
            directions[direction] = directions.get(direction, 0) + 1
            
        stats_text = f"📊 STATISTIQUES DU COVOITURAGE\n\n"
        stats_text += f"Total des annonces: {total_carpools}\n"
        stats_text += f"• Offres de trajets: {offers}\n"
        stats_text += f"• Recherches de trajets: {searches}\n"
        stats_text += f"• Places disponibles: {total_seats}\n\n"
        
        if directions:
            stats_text += "Directions populaires:\n"
            for direction, count in sorted(directions.items(), key=lambda x: x[1], reverse=True):
                stats_text += f"• {direction}: {count} annonce(s)\n"
                
        self.stats_label.configure(text=stats_text)
