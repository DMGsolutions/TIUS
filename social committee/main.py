"""
Application de Comité Social - TIUS
Interface principale avec CustomTkinter
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime
import sys

# Import des modules de l'application
from modules.event_planner import EventPlannerFrame
from modules.availability_poll import AvailabilityPollFrame
from modules.poster_generator import PosterGeneratorFrame
from modules.activity_registration import ActivityRegistrationFrame
from modules.lunch_ordering import LunchOrderingFrame
from modules.carpooling import CarpoolingFrame

class SocialCommitteeApp:
    def __init__(self):
        # Configuration de l'apparence
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        
        # Fenêtre principale
        self.root = ctk.CTk()
        self.root.title("Comité Social")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 600)
        
        # Configuration de la grille
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        
        # Variables de l'application
        self.current_frame = None
        self.data_file = "data/app_data.json"
        self.load_data()
        
        self.create_sidebar()
        self.show_welcome_frame()
        
    def load_data(self):
        """Charge les données de l'application"""
        if not os.path.exists("data"):
            os.makedirs("data")
            
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.app_data = json.load(f)
            except:
                self.app_data = self.get_default_data()
        else:
            self.app_data = self.get_default_data()
            
    def get_default_data(self):
        """Retourne la structure de données par défaut"""
        return {
            "events": [],
            "polls": [],
            "activities": [],
            "registrations": [],
            "lunch_orders": [],
            "carpools": []
        }
        
    def save_data(self):
        """Sauvegarde les données de l'application"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.app_data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de sauvegarder les données: {e}")
            
    def create_sidebar(self):
        """Crée la barre latérale de navigation"""
        self.sidebar = ctk.CTkFrame(self.root, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(10, weight=1)
        
        # Logo/Titre
        self.logo_label = ctk.CTkLabel(
            self.sidebar, 
            text="Comité Social", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Section Organisation d'événements
        self.events_label = ctk.CTkLabel(
            self.sidebar, 
            text="📅 Organisation d'événements", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.events_label.grid(row=1, column=0, padx=20, pady=(20, 5))
        
        self.btn_event_planner = ctk.CTkButton(
            self.sidebar,
            text="Planificateur d'événements",
            command=self.show_event_planner
        )
        self.btn_event_planner.grid(row=2, column=0, padx=20, pady=5)
        
        self.btn_availability_poll = ctk.CTkButton(
            self.sidebar,
            text="Sondage de disponibilité",
            command=self.show_availability_poll
        )
        self.btn_availability_poll.grid(row=3, column=0, padx=20, pady=5)
        
        self.btn_poster_generator = ctk.CTkButton(
            self.sidebar,
            text="Générateur d'affiches",
            command=self.show_poster_generator
        )
        self.btn_poster_generator.grid(row=4, column=0, padx=20, pady=5)
        
        # Section Logistique & inscriptions
        self.logistics_label = ctk.CTkLabel(
            self.sidebar, 
            text="🍕 Logistique & inscriptions", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.logistics_label.grid(row=5, column=0, padx=20, pady=(20, 5))
        
        self.btn_activity_registration = ctk.CTkButton(
            self.sidebar,
            text="Inscriptions activités",
            command=self.show_activity_registration
        )
        self.btn_activity_registration.grid(row=6, column=0, padx=20, pady=5)
        
        self.btn_lunch_ordering = ctk.CTkButton(
            self.sidebar,
            text="Commande de repas",
            command=self.show_lunch_ordering
        )
        self.btn_lunch_ordering.grid(row=7, column=0, padx=20, pady=5)
        
        self.btn_carpooling = ctk.CTkButton(
            self.sidebar,
            text="Covoiturage",
            command=self.show_carpooling
        )
        self.btn_carpooling.grid(row=8, column=0, padx=20, pady=5)
        
        # Bouton de sauvegarde
        self.btn_save = ctk.CTkButton(
            self.sidebar,
            text="💾 Sauvegarder",
            command=self.save_data,
            fg_color="green",
            hover_color="darkgreen"
        )
        self.btn_save.grid(row=11, column=0, padx=20, pady=20)
        
    def clear_main_frame(self):
        """Efface le contenu de la zone principale"""
        if self.current_frame:
            self.current_frame.destroy()
            
    def show_welcome_frame(self):
        """Affiche l'écran d'accueil"""
        self.clear_main_frame()
        
        self.current_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.current_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.current_frame.grid_columnconfigure(0, weight=1)
        self.current_frame.grid_rowconfigure(0, weight=1)
        
        welcome_text = """
        Bienvenue dans l'application du Comité Social ! 🎉
        
        Cette application vous permet de :
        
        📅 Organiser des événements :
        • Planifier et gérer vos événements
        • Créer des sondages de disponibilité
        • Générer des affiches et invitations
        
        🍕 Gérer la logistique :
        • Inscriptions aux activités
        • Commandes de repas
        • Organisation du covoiturage
        
        Utilisez le menu de gauche pour naviguer entre les différentes fonctionnalités.
        """
        
        welcome_label = ctk.CTkLabel(
            self.current_frame,
            text=welcome_text,
            font=ctk.CTkFont(size=16),
            justify="left"
        )
        welcome_label.grid(row=0, column=0, padx=40, pady=40)
        
    def show_event_planner(self):
        """Affiche le planificateur d'événements"""
        self.clear_main_frame()
        self.current_frame = EventPlannerFrame(self.root, self.app_data, self.save_data)
        self.current_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
    def show_availability_poll(self):
        """Affiche l'outil de sondage de disponibilité"""
        self.clear_main_frame()
        self.current_frame = AvailabilityPollFrame(self.root, self.app_data, self.save_data)
        self.current_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
    def show_poster_generator(self):
        """Affiche le générateur d'affiches"""
        self.clear_main_frame()
        self.current_frame = PosterGeneratorFrame(self.root, self.app_data, self.save_data)
        self.current_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
    def show_activity_registration(self):
        """Affiche la gestion des inscriptions"""
        self.clear_main_frame()
        self.current_frame = ActivityRegistrationFrame(self.root, self.app_data, self.save_data)
        self.current_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
    def show_lunch_ordering(self):
        """Affiche la commande de repas"""
        self.clear_main_frame()
        self.current_frame = LunchOrderingFrame(self.root, self.app_data, self.save_data)
        self.current_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
    def show_carpooling(self):
        """Affiche l'outil de covoiturage"""
        self.clear_main_frame()
        self.current_frame = CarpoolingFrame(self.root, self.app_data, self.save_data)
        self.current_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
    def run(self):
        """Lance l'application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = SocialCommitteeApp()
    app.run()
