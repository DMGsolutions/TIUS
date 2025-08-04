"""
Module de planification d'événements
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime, date
import csv
import uuid

class EventPlannerFrame(ctk.CTkFrame):
    def __init__(self, parent, app_data, save_callback):
        super().__init__(parent, corner_radius=0)
        
        self.app_data = app_data
        self.save_callback = save_callback
        
        # Configuration de la grille
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.create_widgets()
        self.refresh_events_list()
        
    def create_widgets(self):
        """Crée les widgets de l'interface"""
        # Titre
        title_label = ctk.CTkLabel(
            self, 
            text="📅 Planificateur d'événements", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=20)
        
        # Frame gauche - Formulaire de création
        self.form_frame = ctk.CTkFrame(self)
        self.form_frame.grid(row=1, column=0, padx=(20, 10), pady=20, sticky="nsew")
        self.form_frame.grid_columnconfigure(1, weight=1)
        
        # Titre du formulaire
        form_title = ctk.CTkLabel(
            self.form_frame,
            text="Créer un nouvel événement",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        form_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Champs du formulaire
        self.title_entry = self.create_form_field(self.form_frame, "Titre de l'événement:", 1)
        self.date_entry = self.create_form_field(self.form_frame, "Date (JJ/MM/AAAA):", 2)
        self.time_entry = self.create_form_field(self.form_frame, "Heure (HH:MM):", 3)
        self.location_entry = self.create_form_field(self.form_frame, "Lieu:", 4)
        
        # Description (zone de texte)
        desc_label = ctk.CTkLabel(self.form_frame, text="Description:")
        desc_label.grid(row=5, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.description_text = ctk.CTkTextbox(self.form_frame, height=100)
        self.description_text.grid(row=6, column=0, padx=20, pady=5, sticky="ew")
        
        # Places disponibles
        self.capacity_entry = self.create_form_field(self.form_frame, "Places disponibles:", 7)
        
        # Boutons
        buttons_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        buttons_frame.grid(row=8, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        self.create_btn = ctk.CTkButton(
            buttons_frame,
            text="Créer l'événement",
            command=self.create_event,
            fg_color="green",
            hover_color="darkgreen"
        )
        self.create_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        self.clear_btn = ctk.CTkButton(
            buttons_frame,
            text="Effacer",
            command=self.clear_form,
            fg_color="gray",
            hover_color="darkgray"
        )
        self.clear_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
        # Frame droite - Liste des événements
        self.events_frame = ctk.CTkFrame(self)
        self.events_frame.grid(row=1, column=1, padx=(10, 20), pady=20, sticky="nsew")
        self.events_frame.grid_columnconfigure(0, weight=1)
        self.events_frame.grid_rowconfigure(1, weight=1)
        
        # Titre de la liste
        events_title = ctk.CTkLabel(
            self.events_frame,
            text="Événements créés",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        events_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Zone de liste avec scrollbar
        self.events_scrollable = ctk.CTkScrollableFrame(self.events_frame)
        self.events_scrollable.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.events_scrollable.grid_columnconfigure(0, weight=1)
        
    def create_form_field(self, parent, label_text, row):
        """Crée un champ de formulaire avec label et entry"""
        label = ctk.CTkLabel(parent, text=label_text)
        label.grid(row=row, column=0, padx=(20, 10), pady=(10, 5), sticky="w")
        
        entry = ctk.CTkEntry(parent)
        entry.grid(row=row, column=1, padx=(10, 20), pady=5, sticky="ew")
        
        return entry
        
    def create_event(self):
        """Crée un nouvel événement"""
        # Validation des champs
        title = self.title_entry.get().strip()
        if not title:
            messagebox.showerror("Erreur", "Le titre est obligatoire")
            return
            
        date_str = self.date_entry.get().strip()
        if not date_str:
            messagebox.showerror("Erreur", "La date est obligatoire")
            return
            
        # Validation du format de date
        try:
            event_date = datetime.strptime(date_str, "%d/%m/%Y").date()
        except ValueError:
            messagebox.showerror("Erreur", "Format de date invalide (utilisez JJ/MM/AAAA)")
            return
            
        time_str = self.time_entry.get().strip()
        location = self.location_entry.get().strip()
        description = self.description_text.get("1.0", "end-1c").strip()
        
        # Validation de la capacité
        capacity_str = self.capacity_entry.get().strip()
        try:
            capacity = int(capacity_str) if capacity_str else None
        except ValueError:
            messagebox.showerror("Erreur", "Le nombre de places doit être un nombre entier")
            return
            
        # Création de l'événement
        event = {
            "id": str(uuid.uuid4()),
            "title": title,
            "date": date_str,
            "time": time_str,
            "location": location,
            "description": description,
            "capacity": capacity,
            "registrations": [],
            "created_at": datetime.now().isoformat()
        }
        
        self.app_data["events"].append(event)
        self.save_callback()
        
        messagebox.showinfo("Succès", f"Événement '{title}' créé avec succès!")
        self.clear_form()
        self.refresh_events_list()
        
    def clear_form(self):
        """Efface le formulaire"""
        self.title_entry.delete(0, "end")
        self.date_entry.delete(0, "end")
        self.time_entry.delete(0, "end")
        self.location_entry.delete(0, "end")
        self.description_text.delete("1.0", "end")
        self.capacity_entry.delete(0, "end")
        
    def refresh_events_list(self):
        """Rafraîchit la liste des événements"""
        # Effacer les widgets existants
        for widget in self.events_scrollable.winfo_children():
            widget.destroy()
            
        # Afficher les événements
        if not self.app_data["events"]:
            no_events_label = ctk.CTkLabel(
                self.events_scrollable,
                text="Aucun événement créé",
                font=ctk.CTkFont(size=14, slant="italic")
            )
            no_events_label.grid(row=0, column=0, padx=20, pady=20)
        else:
            for i, event in enumerate(self.app_data["events"]):
                self.create_event_widget(event, i)
                
    def create_event_widget(self, event, index):
        """Crée un widget pour afficher un événement"""
        event_frame = ctk.CTkFrame(self.events_scrollable)
        event_frame.grid(row=index, column=0, padx=10, pady=5, sticky="ew")
        event_frame.grid_columnconfigure(0, weight=1)
        
        # Titre de l'événement
        title_label = ctk.CTkLabel(
            event_frame,
            text=event["title"],
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="w")
        
        # Informations de l'événement
        info_text = f"📅 {event['date']}"
        if event.get("time"):
            info_text += f" à {event['time']}"
        if event.get("location"):
            info_text += f"\n📍 {event['location']}"
            
        info_label = ctk.CTkLabel(
            event_frame,
            text=info_text,
            font=ctk.CTkFont(size=12),
            justify="left"
        )
        info_label.grid(row=1, column=0, padx=15, pady=5, sticky="w")
        
        # Nombre d'inscrits
        registrations_count = len(event.get("registrations", []))
        capacity_text = f"👥 {registrations_count} inscrit(s)"
        if event.get("capacity"):
            capacity_text += f" / {event['capacity']} places"
            
        capacity_label = ctk.CTkLabel(
            event_frame,
            text=capacity_text,
            font=ctk.CTkFont(size=12)
        )
        capacity_label.grid(row=2, column=0, padx=15, pady=5, sticky="w")
        
        # Boutons d'action
        buttons_frame = ctk.CTkFrame(event_frame, fg_color="transparent")
        buttons_frame.grid(row=3, column=0, padx=15, pady=(5, 15), sticky="ew")
        buttons_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        view_btn = ctk.CTkButton(
            buttons_frame,
            text="Voir inscrits",
            command=lambda e=event: self.view_registrations(e),
            height=25,
            font=ctk.CTkFont(size=12)
        )
        view_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        export_btn = ctk.CTkButton(
            buttons_frame,
            text="Export CSV",
            command=lambda e=event: self.export_registrations(e),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="orange",
            hover_color="darkorange"
        )
        export_btn.grid(row=0, column=1, padx=5, sticky="ew")
        
        delete_btn = ctk.CTkButton(
            buttons_frame,
            text="Supprimer",
            command=lambda e=event: self.delete_event(e),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="red",
            hover_color="darkred"
        )
        delete_btn.grid(row=0, column=2, padx=(5, 0), sticky="ew")
        
    def view_registrations(self, event):
        """Affiche la liste des inscrits"""
        if not event.get("registrations"):
            messagebox.showinfo("Information", "Aucune inscription pour cet événement")
            return
            
        # Créer une fenêtre popup
        popup = ctk.CTkToplevel(self)
        popup.title(f"Inscrits - {event['title']}")
        popup.geometry("400x500")
        popup.transient(self)
        popup.grab_set()
        
        # Titre
        title_label = ctk.CTkLabel(
            popup,
            text=f"Liste des inscrits\n{event['title']}",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.pack(padx=20, pady=20)
        
        # Liste scrollable
        scrollable_frame = ctk.CTkScrollableFrame(popup)
        scrollable_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        for i, registration in enumerate(event["registrations"]):
            reg_frame = ctk.CTkFrame(scrollable_frame)
            reg_frame.pack(fill="x", padx=10, pady=5)
            
            name_label = ctk.CTkLabel(
                reg_frame,
                text=f"{i+1}. {registration.get('name', 'Nom non spécifié')}",
                font=ctk.CTkFont(size=14)
            )
            name_label.pack(padx=15, pady=10)
            
            if registration.get('email'):
                email_label = ctk.CTkLabel(
                    reg_frame,
                    text=registration['email'],
                    font=ctk.CTkFont(size=12),
                    text_color="gray"
                )
                email_label.pack(padx=15, pady=(0, 10))
                
    def export_registrations(self, event):
        """Exporte la liste des inscrits en CSV"""
        if not event.get("registrations"):
            messagebox.showinfo("Information", "Aucune inscription à exporter")
            return
            
        # Choisir le fichier de destination
        filename = filedialog.asksaveasfilename(
            title="Exporter les inscriptions",
            defaultextension=".csv",
            filetypes=[("Fichiers CSV", "*.csv")],
            initialname=f"inscrits_{event['title'].replace(' ', '_')}.csv"
        )
        
        if not filename:
            return
            
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                
                # En-têtes
                writer.writerow(["Nom", "Email", "Date d'inscription"])
                
                # Données
                for registration in event["registrations"]:
                    writer.writerow([
                        registration.get("name", ""),
                        registration.get("email", ""),
                        registration.get("registration_date", "")
                    ])
                    
            messagebox.showinfo("Succès", f"Export réussi vers {filename}")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {e}")
            
    def delete_event(self, event):
        """Supprime un événement"""
        if messagebox.askyesno(
            "Confirmation", 
            f"Êtes-vous sûr de vouloir supprimer l'événement '{event['title']}' ?"
        ):
            self.app_data["events"].remove(event)
            self.save_callback()
            self.refresh_events_list()
            messagebox.showinfo("Succès", "Événement supprimé")
