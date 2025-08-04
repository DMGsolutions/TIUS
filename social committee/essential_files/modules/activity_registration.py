"""
Module de gestion des inscriptions aux activités
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime, date
import csv
import uuid

class ActivityRegistrationFrame(ctk.CTkFrame):
    def __init__(self, parent, app_data, save_callback):
        super().__init__(parent, corner_radius=0)
        
        self.app_data = app_data
        self.save_callback = save_callback
        
        # Configuration de la grille
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.create_widgets()
        self.refresh_activities_list()
        
    def create_widgets(self):
        """Crée les widgets de l'interface"""
        # Titre
        title_label = ctk.CTkLabel(
            self, 
            text="🎯 Gestion des inscriptions", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=20)
        
        # Frame gauche - Gestion des activités
        self.management_frame = ctk.CTkFrame(self)
        self.management_frame.grid(row=1, column=0, padx=(20, 10), pady=20, sticky="nsew")
        self.management_frame.grid_columnconfigure(1, weight=1)
        
        # Onglets
        self.tabview = ctk.CTkTabview(self.management_frame)
        self.tabview.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        
        # Onglet création d'activité
        self.tabview.add("Créer activité")
        self.create_activity_tab = self.tabview.tab("Créer activité")
        self.create_activity_tab.grid_columnconfigure(1, weight=1)
        self.setup_create_activity_tab()
        
        # Onglet inscription
        self.tabview.add("S'inscrire")
        self.register_tab = self.tabview.tab("S'inscrire")
        self.register_tab.grid_columnconfigure(1, weight=1)
        self.setup_register_tab()
        
        # Frame droite - Liste des activités
        self.activities_frame = ctk.CTkFrame(self)
        self.activities_frame.grid(row=1, column=1, padx=(10, 20), pady=20, sticky="nsew")
        self.activities_frame.grid_columnconfigure(0, weight=1)
        self.activities_frame.grid_rowconfigure(1, weight=1)
        
        # Titre de la liste
        activities_title = ctk.CTkLabel(
            self.activities_frame,
            text="Activités disponibles",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        activities_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Zone de liste avec scrollbar
        self.activities_scrollable = ctk.CTkScrollableFrame(self.activities_frame)
        self.activities_scrollable.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.activities_scrollable.grid_columnconfigure(0, weight=1)
        
    def setup_create_activity_tab(self):
        """Configure l'onglet de création d'activité"""
        # Titre
        create_title = ctk.CTkLabel(
            self.create_activity_tab,
            text="Créer une nouvelle activité",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        create_title.grid(row=0, column=0, padx=20, pady=20)
        
        # Formulaire
        self.activity_name_entry = self.create_form_field(self.create_activity_tab, "Nom de l'activité:", 1)
        self.activity_date_entry = self.create_form_field(self.create_activity_tab, "Date (JJ/MM/AAAA):", 2)
        self.activity_time_entry = self.create_form_field(self.create_activity_tab, "Heure:", 3)
        self.activity_location_entry = self.create_form_field(self.create_activity_tab, "Lieu:", 4)
        self.activity_capacity_entry = self.create_form_field(self.create_activity_tab, "Places disponibles:", 5)
        
        # Description
        desc_label = ctk.CTkLabel(self.create_activity_tab, text="Description:")
        desc_label.grid(row=6, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.activity_description_text = ctk.CTkTextbox(self.create_activity_tab, height=100)
        self.activity_description_text.grid(row=7, column=0, padx=20, pady=5, sticky="ew")
        
        # Prix (optionnel)
        self.activity_price_entry = self.create_form_field(self.create_activity_tab, "Prix (€, optionnel):", 8)
        
        # Boutons
        buttons_frame = ctk.CTkFrame(self.create_activity_tab, fg_color="transparent")
        buttons_frame.grid(row=9, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        create_btn = ctk.CTkButton(
            buttons_frame,
            text="Créer l'activité",
            command=self.create_activity,
            fg_color="green",
            hover_color="darkgreen"
        )
        create_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        clear_btn = ctk.CTkButton(
            buttons_frame,
            text="Effacer",
            command=self.clear_activity_form,
            fg_color="gray",
            hover_color="darkgray"
        )
        clear_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
    def setup_register_tab(self):
        """Configure l'onglet d'inscription"""
        # Titre
        register_title = ctk.CTkLabel(
            self.register_tab,
            text="S'inscrire à une activité",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        register_title.grid(row=0, column=0, padx=20, pady=20)
        
        # Informations du participant
        self.participant_name_entry = self.create_form_field(self.register_tab, "Nom complet:", 1)
        self.participant_email_entry = self.create_form_field(self.register_tab, "Email:", 2)
        self.participant_phone_entry = self.create_form_field(self.register_tab, "Téléphone (optionnel):", 3)
        
        # Sélection d'activités
        activities_label = ctk.CTkLabel(self.register_tab, text="Sélectionner les activités:")
        activities_label.grid(row=4, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Frame pour les checkboxes d'activités
        self.activities_checkbox_frame = ctk.CTkScrollableFrame(self.register_tab, height=200)
        self.activities_checkbox_frame.grid(row=5, column=0, padx=20, pady=10, sticky="ew")
        
        # Variables pour les checkboxes
        self.activity_vars = {}
        
        # Commentaires
        comments_label = ctk.CTkLabel(self.register_tab, text="Commentaires (optionnel):")
        comments_label.grid(row=6, column=0, padx=20, pady=(20, 5), sticky="w")
        
        self.comments_text = ctk.CTkTextbox(self.register_tab, height=80)
        self.comments_text.grid(row=7, column=0, padx=20, pady=5, sticky="ew")
        
        # Bouton d'inscription
        register_btn = ctk.CTkButton(
            self.register_tab,
            text="S'inscrire aux activités sélectionnées",
            command=self.register_participant,
            fg_color="blue",
            hover_color="darkblue"
        )
        register_btn.grid(row=8, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        
        # Actualiser la liste des activités pour inscription
        self.refresh_registration_activities()
        
    def create_form_field(self, parent, label_text, row):
        """Crée un champ de formulaire avec label et entry"""
        label = ctk.CTkLabel(parent, text=label_text)
        label.grid(row=row, column=0, padx=(20, 10), pady=(10, 5), sticky="w")
        
        entry = ctk.CTkEntry(parent)
        entry.grid(row=row, column=1, padx=(10, 20), pady=5, sticky="ew")
        
        return entry
        
    def create_activity(self):
        """Crée une nouvelle activité"""
        # Validation
        name = self.activity_name_entry.get().strip()
        if not name:
            messagebox.showerror("Erreur", "Le nom de l'activité est obligatoire")
            return
            
        date_str = self.activity_date_entry.get().strip()
        if not date_str:
            messagebox.showerror("Erreur", "La date est obligatoire")
            return
            
        # Validation du format de date
        try:
            activity_date = datetime.strptime(date_str, "%d/%m/%Y").date()
        except ValueError:
            messagebox.showerror("Erreur", "Format de date invalide (utilisez JJ/MM/AAAA)")
            return
            
        # Validation de la capacité
        capacity_str = self.activity_capacity_entry.get().strip()
        try:
            capacity = int(capacity_str) if capacity_str else None
        except ValueError:
            messagebox.showerror("Erreur", "Le nombre de places doit être un nombre entier")
            return
            
        # Validation du prix
        price_str = self.activity_price_entry.get().strip()
        try:
            price = float(price_str) if price_str else None
        except ValueError:
            messagebox.showerror("Erreur", "Le prix doit être un nombre")
            return
            
        # Création de l'activité
        activity = {
            "id": str(uuid.uuid4()),
            "name": name,
            "date": date_str,
            "time": self.activity_time_entry.get().strip(),
            "location": self.activity_location_entry.get().strip(),
            "description": self.activity_description_text.get("1.0", "end-1c").strip(),
            "capacity": capacity,
            "price": price,
            "registrations": [],
            "created_at": datetime.now().isoformat()
        }
        
        self.app_data["activities"].append(activity)
        self.save_callback()
        
        messagebox.showinfo("Succès", f"Activité '{name}' créée avec succès!")
        self.clear_activity_form()
        self.refresh_activities_list()
        self.refresh_registration_activities()
        
    def clear_activity_form(self):
        """Efface le formulaire de création d'activité"""
        self.activity_name_entry.delete(0, "end")
        self.activity_date_entry.delete(0, "end")
        self.activity_time_entry.delete(0, "end")
        self.activity_location_entry.delete(0, "end")
        self.activity_capacity_entry.delete(0, "end")
        self.activity_description_text.delete("1.0", "end")
        self.activity_price_entry.delete(0, "end")
        
    def refresh_registration_activities(self):
        """Actualise la liste des activités pour inscription"""
        # Effacer les checkboxes existantes
        for widget in self.activities_checkbox_frame.winfo_children():
            widget.destroy()
            
        self.activity_vars = {}
        
        # Ajouter les activités disponibles
        available_activities = [
            activity for activity in self.app_data["activities"]
            if activity.get("capacity") is None or len(activity.get("registrations", [])) < activity["capacity"]
        ]
        
        if not available_activities:
            no_activities_label = ctk.CTkLabel(
                self.activities_checkbox_frame,
                text="Aucune activité disponible",
                font=ctk.CTkFont(size=12, slant="italic")
            )
            no_activities_label.pack(padx=10, pady=10)
        else:
            for activity in available_activities:
                var = tk.BooleanVar()
                self.activity_vars[activity["id"]] = var
                
                # Texte de l'activité
                activity_text = f"{activity['name']}"
                if activity.get("date"):
                    activity_text += f" - {activity['date']}"
                if activity.get("time"):
                    activity_text += f" à {activity['time']}"
                if activity.get("price"):
                    activity_text += f" ({activity['price']}€)"
                    
                # Afficher les places restantes
                registered_count = len(activity.get("registrations", []))
                if activity.get("capacity"):
                    remaining = activity["capacity"] - registered_count
                    activity_text += f" - {remaining} places restantes"
                    
                checkbox = ctk.CTkCheckBox(
                    self.activities_checkbox_frame,
                    text=activity_text,
                    variable=var
                )
                checkbox.pack(padx=10, pady=5, anchor="w")
                
    def register_participant(self):
        """Inscrit un participant aux activités sélectionnées"""
        # Validation
        name = self.participant_name_entry.get().strip()
        if not name:
            messagebox.showerror("Erreur", "Le nom est obligatoire")
            return
            
        email = self.participant_email_entry.get().strip()
        if not email:
            messagebox.showerror("Erreur", "L'email est obligatoire")
            return
            
        # Vérifier qu'au moins une activité est sélectionnée
        selected_activities = [
            activity_id for activity_id, var in self.activity_vars.items()
            if var.get()
        ]
        
        if not selected_activities:
            messagebox.showerror("Erreur", "Veuillez sélectionner au moins une activité")
            return
            
        # Vérifier la disponibilité et inscrire
        registered_activities = []
        for activity_id in selected_activities:
            # Trouver l'activité
            activity = next((a for a in self.app_data["activities"] if a["id"] == activity_id), None)
            if not activity:
                continue
                
            # Vérifier la capacité
            if activity.get("capacity"):
                current_registrations = len(activity.get("registrations", []))
                if current_registrations >= activity["capacity"]:
                    messagebox.showwarning(
                        "Attention", 
                        f"L'activité '{activity['name']}' est complète"
                    )
                    continue
                    
            # Vérifier si déjà inscrit
            existing_registration = next(
                (r for r in activity.get("registrations", []) if r.get("email") == email), 
                None
            )
            if existing_registration:
                messagebox.showwarning(
                    "Attention", 
                    f"Vous êtes déjà inscrit à '{activity['name']}'"
                )
                continue
                
            # Ajouter l'inscription
            registration = {
                "id": str(uuid.uuid4()),
                "name": name,
                "email": email,
                "phone": self.participant_phone_entry.get().strip(),
                "comments": self.comments_text.get("1.0", "end-1c").strip(),
                "registration_date": datetime.now().isoformat()
            }
            
            activity["registrations"].append(registration)
            registered_activities.append(activity["name"])
            
        if registered_activities:
            self.save_callback()
            activities_list = ", ".join(registered_activities)
            messagebox.showinfo(
                "Succès", 
                f"Inscription réussie pour: {activities_list}"
            )
            
            # Effacer le formulaire
            self.participant_name_entry.delete(0, "end")
            self.participant_email_entry.delete(0, "end")
            self.participant_phone_entry.delete(0, "end")
            self.comments_text.delete("1.0", "end")
            
            # Décocher toutes les activités
            for var in self.activity_vars.values():
                var.set(False)
                
            # Actualiser les listes
            self.refresh_activities_list()
            self.refresh_registration_activities()
        else:
            messagebox.showwarning("Attention", "Aucune inscription n'a pu être effectuée")
            
    def refresh_activities_list(self):
        """Rafraîchit la liste des activités"""
        # Effacer les widgets existants
        for widget in self.activities_scrollable.winfo_children():
            widget.destroy()
            
        # Afficher les activités
        if not self.app_data["activities"]:
            no_activities_label = ctk.CTkLabel(
                self.activities_scrollable,
                text="Aucune activité créée",
                font=ctk.CTkFont(size=14, slant="italic")
            )
            no_activities_label.grid(row=0, column=0, padx=20, pady=20)
        else:
            for i, activity in enumerate(self.app_data["activities"]):
                self.create_activity_widget(activity, i)
                
    def create_activity_widget(self, activity, index):
        """Crée un widget pour afficher une activité"""
        activity_frame = ctk.CTkFrame(self.activities_scrollable)
        activity_frame.grid(row=index, column=0, padx=10, pady=5, sticky="ew")
        activity_frame.grid_columnconfigure(0, weight=1)
        
        # Nom de l'activité
        name_label = ctk.CTkLabel(
            activity_frame,
            text=activity["name"],
            font=ctk.CTkFont(size=16, weight="bold")
        )
        name_label.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="w")
        
        # Informations de l'activité
        info_text = f"📅 {activity['date']}"
        if activity.get("time"):
            info_text += f" à {activity['time']}"
        if activity.get("location"):
            info_text += f"\n📍 {activity['location']}"
        if activity.get("price"):
            info_text += f"\n💰 {activity['price']}€"
            
        info_label = ctk.CTkLabel(
            activity_frame,
            text=info_text,
            font=ctk.CTkFont(size=12),
            justify="left"
        )
        info_label.grid(row=1, column=0, padx=15, pady=5, sticky="w")
        
        # Nombre d'inscrits et places
        registrations_count = len(activity.get("registrations", []))
        capacity_text = f"👥 {registrations_count} inscrit(s)"
        
        if activity.get("capacity"):
            remaining = activity["capacity"] - registrations_count
            capacity_text += f" / {activity['capacity']} places"
            if remaining == 0:
                capacity_text += " (COMPLET)"
        else:
            capacity_text += " (illimité)"
            
        capacity_label = ctk.CTkLabel(
            activity_frame,
            text=capacity_text,
            font=ctk.CTkFont(size=12),
            text_color="red" if activity.get("capacity") and registrations_count >= activity["capacity"] else None
        )
        capacity_label.grid(row=2, column=0, padx=15, pady=5, sticky="w")
        
        # Description
        if activity.get("description"):
            desc_text = activity["description"][:100] + ("..." if len(activity["description"]) > 100 else "")
            desc_label = ctk.CTkLabel(
                activity_frame,
                text=desc_text,
                font=ctk.CTkFont(size=11),
                text_color="gray",
                wraplength=400
            )
            desc_label.grid(row=3, column=0, padx=15, pady=5, sticky="w")
            
        # Boutons d'action
        buttons_frame = ctk.CTkFrame(activity_frame, fg_color="transparent")
        buttons_frame.grid(row=4, column=0, padx=15, pady=(5, 15), sticky="ew")
        buttons_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        view_btn = ctk.CTkButton(
            buttons_frame,
            text="Voir inscrits",
            command=lambda a=activity: self.view_registrations(a),
            height=25,
            font=ctk.CTkFont(size=12)
        )
        view_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        export_btn = ctk.CTkButton(
            buttons_frame,
            text="Export CSV",
            command=lambda a=activity: self.export_registrations(a),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="orange",
            hover_color="darkorange"
        )
        export_btn.grid(row=0, column=1, padx=5, sticky="ew")
        
        delete_btn = ctk.CTkButton(
            buttons_frame,
            text="Supprimer",
            command=lambda a=activity: self.delete_activity(a),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="red",
            hover_color="darkred"
        )
        delete_btn.grid(row=0, column=2, padx=(5, 0), sticky="ew")
        
    def view_registrations(self, activity):
        """Affiche la liste des inscrits à une activité"""
        if not activity.get("registrations"):
            messagebox.showinfo("Information", "Aucune inscription pour cette activité")
            return
            
        # Créer une fenêtre popup
        popup = ctk.CTkToplevel(self)
        popup.title(f"Inscrits - {activity['name']}")
        popup.geometry("500x600")
        popup.transient(self)
        popup.grab_set()
        
        # Titre
        title_label = ctk.CTkLabel(
            popup,
            text=f"Liste des inscrits\n{activity['name']}",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.pack(padx=20, pady=20)
        
        # Informations sur l'activité
        info_text = f"Date: {activity['date']}"
        if activity.get("time"):
            info_text += f" à {activity['time']}"
        if activity.get("location"):
            info_text += f"\nLieu: {activity['location']}"
        if activity.get("price"):
            info_text += f"\nPrix: {activity['price']}€"
            
        info_label = ctk.CTkLabel(popup, text=info_text, font=ctk.CTkFont(size=12))
        info_label.pack(padx=20, pady=(0, 20))
        
        # Liste scrollable
        scrollable_frame = ctk.CTkScrollableFrame(popup)
        scrollable_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        for i, registration in enumerate(activity["registrations"]):
            reg_frame = ctk.CTkFrame(scrollable_frame)
            reg_frame.pack(fill="x", padx=10, pady=5)
            
            # Nom
            name_label = ctk.CTkLabel(
                reg_frame,
                text=f"{i+1}. {registration.get('name', 'Nom non spécifié')}",
                font=ctk.CTkFont(size=14, weight="bold")
            )
            name_label.pack(padx=15, pady=(10, 5), anchor="w")
            
            # Email
            if registration.get('email'):
                email_label = ctk.CTkLabel(
                    reg_frame,
                    text=f"📧 {registration['email']}",
                    font=ctk.CTkFont(size=12)
                )
                email_label.pack(padx=15, pady=2, anchor="w")
                
            # Téléphone
            if registration.get('phone'):
                phone_label = ctk.CTkLabel(
                    reg_frame,
                    text=f"📞 {registration['phone']}",
                    font=ctk.CTkFont(size=12)
                )
                phone_label.pack(padx=15, pady=2, anchor="w")
                
            # Commentaires
            if registration.get('comments'):
                comments_label = ctk.CTkLabel(
                    reg_frame,
                    text=f"💬 {registration['comments']}",
                    font=ctk.CTkFont(size=11),
                    text_color="gray",
                    wraplength=400
                )
                comments_label.pack(padx=15, pady=2, anchor="w")
                
            # Date d'inscription
            if registration.get('registration_date'):
                try:
                    reg_date = datetime.fromisoformat(registration['registration_date'])
                    date_label = ctk.CTkLabel(
                        reg_frame,
                        text=f"Inscrit le: {reg_date.strftime('%d/%m/%Y à %H:%M')}",
                        font=ctk.CTkFont(size=10),
                        text_color="gray"
                    )
                    date_label.pack(padx=15, pady=(2, 10), anchor="w")
                except:
                    pass
                    
    def export_registrations(self, activity):
        """Exporte la liste des inscrits en CSV"""
        if not activity.get("registrations"):
            messagebox.showinfo("Information", "Aucune inscription à exporter")
            return
            
        # Choisir le fichier de destination
        filename = filedialog.asksaveasfilename(
            title="Exporter les inscriptions",
            defaultextension=".csv",
            filetypes=[("Fichiers CSV", "*.csv")],
            initialname=f"inscrits_{activity['name'].replace(' ', '_')}.csv"
        )
        
        if not filename:
            return
            
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                
                # En-têtes
                writer.writerow([
                    "Nom", "Email", "Téléphone", "Commentaires", "Date d'inscription"
                ])
                
                # Données
                for registration in activity["registrations"]:
                    reg_date = ""
                    if registration.get("registration_date"):
                        try:
                            reg_date = datetime.fromisoformat(registration["registration_date"]).strftime('%d/%m/%Y %H:%M')
                        except:
                            reg_date = registration["registration_date"]
                            
                    writer.writerow([
                        registration.get("name", ""),
                        registration.get("email", ""),
                        registration.get("phone", ""),
                        registration.get("comments", ""),
                        reg_date
                    ])
                    
            messagebox.showinfo("Succès", f"Export réussi vers {filename}")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {e}")
            
    def delete_activity(self, activity):
        """Supprime une activité"""
        if messagebox.askyesno(
            "Confirmation", 
            f"Êtes-vous sûr de vouloir supprimer l'activité '{activity['name']}' ?\n"
            f"Cela supprimera aussi toutes les inscriptions ({len(activity.get('registrations', []))} personnes)."
        ):
            self.app_data["activities"].remove(activity)
            self.save_callback()
            self.refresh_activities_list()
            self.refresh_registration_activities()
            messagebox.showinfo("Succès", "Activité supprimée")
