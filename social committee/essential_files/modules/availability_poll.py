"""
Module de sondage de disponibilité (style Doodle)
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from datetime import datetime, date, timedelta
import uuid
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class AvailabilityPollFrame(ctk.CTkFrame):
    def __init__(self, parent, app_data, save_callback):
        super().__init__(parent, corner_radius=0)
        
        self.app_data = app_data
        self.save_callback = save_callback
        
        # Configuration de la grille
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.create_widgets()
        self.refresh_polls_list()
        
    def create_widgets(self):
        """Crée les widgets de l'interface"""
        # Titre
        title_label = ctk.CTkLabel(
            self, 
            text="📊 Sondage de disponibilité", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=20)
        
        # Frame gauche - Création de sondage
        self.form_frame = ctk.CTkFrame(self)
        self.form_frame.grid(row=1, column=0, padx=(20, 10), pady=20, sticky="nsew")
        self.form_frame.grid_columnconfigure(1, weight=1)
        
        # Titre du formulaire
        form_title = ctk.CTkLabel(
            self.form_frame,
            text="Créer un sondage",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        form_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Titre du sondage
        self.poll_title_entry = self.create_form_field(self.form_frame, "Titre du sondage:", 1)
        
        # Description
        desc_label = ctk.CTkLabel(self.form_frame, text="Description:")
        desc_label.grid(row=2, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.description_text = ctk.CTkTextbox(self.form_frame, height=80)
        self.description_text.grid(row=3, column=0, padx=20, pady=5, sticky="ew")
        
        # Section dates/heures
        dates_label = ctk.CTkLabel(
            self.form_frame,
            text="Options de dates/heures:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        dates_label.grid(row=4, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Frame pour les options de dates
        self.dates_frame = ctk.CTkScrollableFrame(self.form_frame, height=150)
        self.dates_frame.grid(row=5, column=0, padx=20, pady=5, sticky="ew")
        self.dates_frame.grid_columnconfigure(0, weight=1)
        
        # Liste des options de dates
        self.date_options = []
        
        # Boutons pour gérer les options
        dates_buttons_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        dates_buttons_frame.grid(row=6, column=0, padx=20, pady=10, sticky="ew")
        dates_buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        add_date_btn = ctk.CTkButton(
            dates_buttons_frame,
            text="Ajouter une option",
            command=self.add_date_option,
            height=30
        )
        add_date_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        # Boutons principaux
        main_buttons_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        main_buttons_frame.grid(row=7, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        main_buttons_frame.grid_columnconfigure((0, 1), weight=1)
        
        create_poll_btn = ctk.CTkButton(
            main_buttons_frame,
            text="Créer le sondage",
            command=self.create_poll,
            fg_color="green",
            hover_color="darkgreen"
        )
        create_poll_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        clear_btn = ctk.CTkButton(
            main_buttons_frame,
            text="Effacer",
            command=self.clear_form,
            fg_color="gray",
            hover_color="darkgray"
        )
        clear_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
        # Frame droite - Liste des sondages
        self.polls_frame = ctk.CTkFrame(self)
        self.polls_frame.grid(row=1, column=1, padx=(10, 20), pady=20, sticky="nsew")
        self.polls_frame.grid_columnconfigure(0, weight=1)
        self.polls_frame.grid_rowconfigure(1, weight=1)
        
        # Titre de la liste
        polls_title = ctk.CTkLabel(
            self.polls_frame,
            text="Sondages créés",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        polls_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Zone de liste avec scrollbar
        self.polls_scrollable = ctk.CTkScrollableFrame(self.polls_frame)
        self.polls_scrollable.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.polls_scrollable.grid_columnconfigure(0, weight=1)
        
        # Ajouter une première option de date
        self.add_date_option()
        
    def create_form_field(self, parent, label_text, row):
        """Crée un champ de formulaire avec label et entry"""
        label = ctk.CTkLabel(parent, text=label_text)
        label.grid(row=row, column=0, padx=(20, 10), pady=(10, 5), sticky="w")
        
        entry = ctk.CTkEntry(parent)
        entry.grid(row=row, column=1, padx=(10, 20), pady=5, sticky="ew")
        
        return entry
        
    def add_date_option(self):
        """Ajoute une nouvelle option de date/heure"""
        option_frame = ctk.CTkFrame(self.dates_frame)
        option_frame.grid(row=len(self.date_options), column=0, padx=10, pady=5, sticky="ew")
        option_frame.grid_columnconfigure((0, 1), weight=1)
        
        # Date
        date_entry = ctk.CTkEntry(option_frame, placeholder_text="JJ/MM/AAAA")
        date_entry.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="ew")
        
        # Heure
        time_entry = ctk.CTkEntry(option_frame, placeholder_text="HH:MM")
        time_entry.grid(row=0, column=1, padx=5, pady=10, sticky="ew")
        
        # Bouton supprimer
        remove_btn = ctk.CTkButton(
            option_frame,
            text="✕",
            width=30,
            command=lambda: self.remove_date_option(option_frame),
            fg_color="red",
            hover_color="darkred"
        )
        remove_btn.grid(row=0, column=2, padx=(5, 10), pady=10)
        
        self.date_options.append({
            "frame": option_frame,
            "date_entry": date_entry,
            "time_entry": time_entry
        })
        
    def remove_date_option(self, option_frame):
        """Supprime une option de date"""
        # Trouver et supprimer l'option
        for i, option in enumerate(self.date_options):
            if option["frame"] == option_frame:
                option_frame.destroy()
                self.date_options.pop(i)
                break
                
        # Réorganiser les indices
        for i, option in enumerate(self.date_options):
            option["frame"].grid(row=i, column=0, padx=10, pady=5, sticky="ew")
            
    def create_poll(self):
        """Crée un nouveau sondage"""
        # Validation
        title = self.poll_title_entry.get().strip()
        if not title:
            messagebox.showerror("Erreur", "Le titre est obligatoire")
            return
            
        if not self.date_options:
            messagebox.showerror("Erreur", "Au moins une option de date est requise")
            return
            
        # Collecter les options
        options = []
        for option in self.date_options:
            date_str = option["date_entry"].get().strip()
            time_str = option["time_entry"].get().strip()
            
            if date_str:  # Ignorer les options vides
                # Validation du format de date
                try:
                    datetime.strptime(date_str, "%d/%m/%Y")
                    options.append({
                        "date": date_str,
                        "time": time_str,
                        "votes": []
                    })
                except ValueError:
                    messagebox.showerror("Erreur", f"Format de date invalide: {date_str}")
                    return
                    
        if not options:
            messagebox.showerror("Erreur", "Au moins une option de date valide est requise")
            return
            
        # Créer le sondage
        poll = {
            "id": str(uuid.uuid4()),
            "title": title,
            "description": self.description_text.get("1.0", "end-1c").strip(),
            "options": options,
            "created_at": datetime.now().isoformat(),
            "participants": []
        }
        
        self.app_data["polls"].append(poll)
        self.save_callback()
        
        messagebox.showinfo("Succès", f"Sondage '{title}' créé avec succès!")
        self.clear_form()
        self.refresh_polls_list()
        
    def clear_form(self):
        """Efface le formulaire"""
        self.poll_title_entry.delete(0, "end")
        self.description_text.delete("1.0", "end")
        
        # Supprimer toutes les options sauf une
        for option in self.date_options[1:]:
            option["frame"].destroy()
        self.date_options = self.date_options[:1] if self.date_options else []
        
        # Effacer la première option
        if self.date_options:
            self.date_options[0]["date_entry"].delete(0, "end")
            self.date_options[0]["time_entry"].delete(0, "end")
            
    def refresh_polls_list(self):
        """Rafraîchit la liste des sondages"""
        # Effacer les widgets existants
        for widget in self.polls_scrollable.winfo_children():
            widget.destroy()
            
        # Afficher les sondages
        if not self.app_data["polls"]:
            no_polls_label = ctk.CTkLabel(
                self.polls_scrollable,
                text="Aucun sondage créé",
                font=ctk.CTkFont(size=14, slant="italic")
            )
            no_polls_label.grid(row=0, column=0, padx=20, pady=20)
        else:
            for i, poll in enumerate(self.app_data["polls"]):
                self.create_poll_widget(poll, i)
                
    def create_poll_widget(self, poll, index):
        """Crée un widget pour afficher un sondage"""
        poll_frame = ctk.CTkFrame(self.polls_scrollable)
        poll_frame.grid(row=index, column=0, padx=10, pady=5, sticky="ew")
        poll_frame.grid_columnconfigure(0, weight=1)
        
        # Titre du sondage
        title_label = ctk.CTkLabel(
            poll_frame,
            text=poll["title"],
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="w")
        
        # Description
        if poll.get("description"):
            desc_label = ctk.CTkLabel(
                poll_frame,
                text=poll["description"][:100] + ("..." if len(poll["description"]) > 100 else ""),
                font=ctk.CTkFont(size=12),
                text_color="gray"
            )
            desc_label.grid(row=1, column=0, padx=15, pady=5, sticky="w")
            
        # Nombre d'options et participants
        info_text = f"📊 {len(poll['options'])} options • {len(poll.get('participants', []))} participant(s)"
        info_label = ctk.CTkLabel(
            poll_frame,
            text=info_text,
            font=ctk.CTkFont(size=12)
        )
        info_label.grid(row=2, column=0, padx=15, pady=5, sticky="w")
        
        # Boutons d'action
        buttons_frame = ctk.CTkFrame(poll_frame, fg_color="transparent")
        buttons_frame.grid(row=3, column=0, padx=15, pady=(5, 15), sticky="ew")
        buttons_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        vote_btn = ctk.CTkButton(
            buttons_frame,
            text="Voter",
            command=lambda p=poll: self.open_voting_window(p),
            height=25,
            font=ctk.CTkFont(size=12)
        )
        vote_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        results_btn = ctk.CTkButton(
            buttons_frame,
            text="Résultats",
            command=lambda p=poll: self.show_results(p),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="orange",
            hover_color="darkorange"
        )
        results_btn.grid(row=0, column=1, padx=5, sticky="ew")
        
        chart_btn = ctk.CTkButton(
            buttons_frame,
            text="Graphique",
            command=lambda p=poll: self.show_chart(p),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="purple",
            hover_color="darkviolet"
        )
        chart_btn.grid(row=0, column=2, padx=5, sticky="ew")
        
        delete_btn = ctk.CTkButton(
            buttons_frame,
            text="Supprimer",
            command=lambda p=poll: self.delete_poll(p),
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="red",
            hover_color="darkred"
        )
        delete_btn.grid(row=0, column=3, padx=(5, 0), sticky="ew")
        
    def open_voting_window(self, poll):
        """Ouvre la fenêtre de vote"""
        popup = ctk.CTkToplevel(self)
        popup.title(f"Voter - {poll['title']}")
        popup.geometry("500x600")
        popup.transient(self)
        popup.grab_set()
        
        # Titre
        title_label = ctk.CTkLabel(
            popup,
            text=f"Votez pour: {poll['title']}",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.pack(padx=20, pady=20)
        
        # Description
        if poll.get("description"):
            desc_label = ctk.CTkLabel(
                popup,
                text=poll["description"],
                font=ctk.CTkFont(size=12),
                wraplength=450
            )
            desc_label.pack(padx=20, pady=(0, 20))
            
        # Nom du participant
        name_label = ctk.CTkLabel(popup, text="Votre nom:")
        name_label.pack(padx=20, pady=(0, 5))
        
        name_entry = ctk.CTkEntry(popup, width=300)
        name_entry.pack(padx=20, pady=(0, 20))
        
        # Options de vote
        options_label = ctk.CTkLabel(
            popup,
            text="Cochez vos disponibilités:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        options_label.pack(padx=20, pady=(0, 10))
        
        # Frame scrollable pour les options
        options_frame = ctk.CTkScrollableFrame(popup, height=250)
        options_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Variables pour les checkboxes
        checkbox_vars = []
        for i, option in enumerate(poll["options"]):
            var = tk.BooleanVar()
            checkbox_vars.append(var)
            
            option_text = f"{option['date']}"
            if option.get("time"):
                option_text += f" à {option['time']}"
                
            checkbox = ctk.CTkCheckBox(
                options_frame,
                text=option_text,
                variable=var
            )
            checkbox.pack(padx=10, pady=5, anchor="w")
            
        # Bouton de vote
        def submit_vote():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Erreur", "Veuillez entrer votre nom")
                return
                
            # Vérifier si la personne a déjà voté
            for participant in poll.get("participants", []):
                if participant["name"].lower() == name.lower():
                    if not messagebox.askyesno("Confirmation", "Vous avez déjà voté. Voulez-vous modifier votre vote ?"):
                        return
                    # Supprimer les anciens votes
                    for option in poll["options"]:
                        option["votes"] = [v for v in option["votes"] if v != name]
                    poll["participants"] = [p for p in poll["participants"] if p["name"].lower() != name.lower()]
                    break
                    
            # Enregistrer les nouveaux votes
            selected_options = []
            for i, var in enumerate(checkbox_vars):
                if var.get():
                    poll["options"][i]["votes"].append(name)
                    selected_options.append(i)
                    
            if not selected_options:
                messagebox.showerror("Erreur", "Veuillez sélectionner au moins une option")
                return
                
            # Ajouter le participant
            poll["participants"].append({
                "name": name,
                "vote_date": datetime.now().isoformat(),
                "selected_options": selected_options
            })
            
            self.save_callback()
            messagebox.showinfo("Succès", "Votre vote a été enregistré!")
            popup.destroy()
            self.refresh_polls_list()
            
        vote_btn = ctk.CTkButton(
            popup,
            text="Enregistrer mon vote",
            command=submit_vote,
            fg_color="green",
            hover_color="darkgreen"
        )
        vote_btn.pack(padx=20, pady=20)
        
    def show_results(self, poll):
        """Affiche les résultats du sondage"""
        popup = ctk.CTkToplevel(self)
        popup.title(f"Résultats - {poll['title']}")
        popup.geometry("600x500")
        popup.transient(self)
        popup.grab_set()
        
        # Titre
        title_label = ctk.CTkLabel(
            popup,
            text=f"Résultats: {poll['title']}",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.pack(padx=20, pady=20)
        
        # Frame scrollable pour les résultats
        results_frame = ctk.CTkScrollableFrame(popup)
        results_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        total_participants = len(poll.get("participants", []))
        
        for i, option in enumerate(poll["options"]):
            option_frame = ctk.CTkFrame(results_frame)
            option_frame.pack(fill="x", padx=10, pady=5)
            
            # Titre de l'option
            option_text = f"{option['date']}"
            if option.get("time"):
                option_text += f" à {option['time']}"
                
            option_label = ctk.CTkLabel(
                option_frame,
                text=option_text,
                font=ctk.CTkFont(size=14, weight="bold")
            )
            option_label.pack(padx=15, pady=(10, 5))
            
            # Nombre de votes
            votes_count = len(option.get("votes", []))
            percentage = (votes_count / total_participants * 100) if total_participants > 0 else 0
            
            votes_label = ctk.CTkLabel(
                option_frame,
                text=f"{votes_count} vote(s) ({percentage:.1f}%)",
                font=ctk.CTkFont(size=12)
            )
            votes_label.pack(padx=15, pady=5)
            
            # Liste des votants
            if option.get("votes"):
                voters_text = "Votants: " + ", ".join(option["votes"])
                voters_label = ctk.CTkLabel(
                    option_frame,
                    text=voters_text,
                    font=ctk.CTkFont(size=10),
                    text_color="gray",
                    wraplength=500
                )
                voters_label.pack(padx=15, pady=(0, 10))
                
    def show_chart(self, poll):
        """Affiche un graphique des résultats"""
        popup = ctk.CTkToplevel(self)
        popup.title(f"Graphique - {poll['title']}")
        popup.geometry("800x600")
        popup.transient(self)
        popup.grab_set()
        
        # Préparer les données
        labels = []
        votes = []
        
        for option in poll["options"]:
            label = option["date"]
            if option.get("time"):
                label += f"\n{option['time']}"
            labels.append(label)
            votes.append(len(option.get("votes", [])))
            
        # Créer le graphique
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.bar(labels, votes, color='skyblue', edgecolor='navy', alpha=0.7)
        
        ax.set_title(f"Résultats du sondage: {poll['title']}", fontsize=14, fontweight='bold')
        ax.set_ylabel("Nombre de votes", fontsize=12)
        ax.set_xlabel("Options de dates/heures", fontsize=12)
        
        # Ajouter les valeurs sur les barres
        for bar, vote_count in zip(bars, votes):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                   f'{vote_count}', ha='center', va='bottom')
                   
        # Ajuster les labels de l'axe x
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        # Intégrer le graphique dans tkinter
        canvas = FigureCanvasTkAgg(fig, popup)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=20)
        
    def delete_poll(self, poll):
        """Supprime un sondage"""
        if messagebox.askyesno(
            "Confirmation", 
            f"Êtes-vous sûr de vouloir supprimer le sondage '{poll['title']}' ?"
        ):
            self.app_data["polls"].remove(poll)
            self.save_callback()
            self.refresh_polls_list()
            messagebox.showinfo("Succès", "Sondage supprimé")
