"""
Module de génération d'affiches et d'invitations
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog, colorchooser
from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
import io

class PosterGeneratorFrame(ctk.CTkFrame):
    def __init__(self, parent, app_data, save_callback):
        super().__init__(parent, corner_radius=0)
        
        self.app_data = app_data
        self.save_callback = save_callback
        
        # Configuration de la grille
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Variables pour l'aperçu
        self.preview_image = None
        self.current_template = "moderne"
        self.text_color = "#000000"
        self.background_color = "#FFFFFF"
        self.accent_color = "#3498db"
        
        self.create_widgets()
        self.update_preview()
        
    def create_widgets(self):
        """Crée les widgets de l'interface"""
        # Titre
        title_label = ctk.CTkLabel(
            self, 
            text="🎨 Générateur d'affiches", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=20)
        
        # Frame gauche - Configuration
        self.config_frame = ctk.CTkFrame(self)
        self.config_frame.grid(row=1, column=0, padx=(20, 10), pady=20, sticky="nsew")
        self.config_frame.grid_columnconfigure(1, weight=1)
        
        # Titre de la configuration
        config_title = ctk.CTkLabel(
            self.config_frame,
            text="Configuration de l'affiche",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        config_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Sélection de modèle
        template_label = ctk.CTkLabel(self.config_frame, text="Modèle:")
        template_label.grid(row=1, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.template_var = tk.StringVar(value="moderne")
        template_menu = ctk.CTkOptionMenu(
            self.config_frame,
            values=["moderne", "classique", "coloré", "minimaliste"],
            variable=self.template_var,
            command=self.on_template_change
        )
        template_menu.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
        
        # Informations de l'événement
        self.event_title_entry = self.create_form_field(self.config_frame, "Titre de l'événement:", 3)
        self.event_date_entry = self.create_form_field(self.config_frame, "Date:", 4)
        self.event_time_entry = self.create_form_field(self.config_frame, "Heure:", 5)
        self.event_location_entry = self.create_form_field(self.config_frame, "Lieu:", 6)
        
        # Description
        desc_label = ctk.CTkLabel(self.config_frame, text="Description:")
        desc_label.grid(row=7, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.description_text = ctk.CTkTextbox(self.config_frame, height=80)
        self.description_text.grid(row=8, column=0, padx=20, pady=5, sticky="ew")
        
        # Informations de contact
        self.contact_entry = self.create_form_field(self.config_frame, "Contact:", 9)
        
        # Configuration des couleurs
        colors_label = ctk.CTkLabel(
            self.config_frame,
            text="Couleurs:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        colors_label.grid(row=10, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Boutons de couleur
        colors_frame = ctk.CTkFrame(self.config_frame, fg_color="transparent")
        colors_frame.grid(row=11, column=0, padx=20, pady=5, sticky="ew")
        colors_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        text_color_btn = ctk.CTkButton(
            colors_frame,
            text="Couleur texte",
            command=self.choose_text_color,
            height=30,
            font=ctk.CTkFont(size=12)
        )
        text_color_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        bg_color_btn = ctk.CTkButton(
            colors_frame,
            text="Fond",
            command=self.choose_background_color,
            height=30,
            font=ctk.CTkFont(size=12)
        )
        bg_color_btn.grid(row=0, column=1, padx=5, sticky="ew")
        
        accent_color_btn = ctk.CTkButton(
            colors_frame,
            text="Accent",
            command=self.choose_accent_color,
            height=30,
            font=ctk.CTkFont(size=12)
        )
        accent_color_btn.grid(row=0, column=2, padx=(5, 0), sticky="ew")
        
        # Boutons d'action
        actions_frame = ctk.CTkFrame(self.config_frame, fg_color="transparent")
        actions_frame.grid(row=12, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        actions_frame.grid_columnconfigure((0, 1), weight=1)
        
        preview_btn = ctk.CTkButton(
            actions_frame,
            text="Actualiser aperçu",
            command=self.update_preview,
            fg_color="orange",
            hover_color="darkorange"
        )
        preview_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        export_frame = ctk.CTkFrame(actions_frame, fg_color="transparent")
        export_frame.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky="ew")
        export_frame.grid_columnconfigure((0, 1), weight=1)
        
        export_image_btn = ctk.CTkButton(
            export_frame,
            text="Export Image",
            command=self.export_image,
            fg_color="green",
            hover_color="darkgreen"
        )
        export_image_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        export_pdf_btn = ctk.CTkButton(
            export_frame,
            text="Export PDF",
            command=self.export_pdf,
            fg_color="blue",
            hover_color="darkblue"
        )
        export_pdf_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
        # Frame droite - Aperçu
        self.preview_frame = ctk.CTkFrame(self)
        self.preview_frame.grid(row=1, column=1, padx=(10, 20), pady=20, sticky="nsew")
        self.preview_frame.grid_columnconfigure(0, weight=1)
        self.preview_frame.grid_rowconfigure(1, weight=1)
        
        # Titre de l'aperçu
        preview_title = ctk.CTkLabel(
            self.preview_frame,
            text="Aperçu",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        preview_title.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Zone d'aperçu
        self.preview_label = ctk.CTkLabel(
            self.preview_frame,
            text="Aperçu de l'affiche",
            width=400,
            height=500
        )
        self.preview_label.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")
        
    def create_form_field(self, parent, label_text, row):
        """Crée un champ de formulaire avec label et entry"""
        label = ctk.CTkLabel(parent, text=label_text)
        label.grid(row=row, column=0, padx=(20, 10), pady=(10, 5), sticky="w")
        
        entry = ctk.CTkEntry(parent)
        entry.grid(row=row, column=1, padx=(10, 20), pady=5, sticky="ew")
        
        return entry
        
    def on_template_change(self, value):
        """Gère le changement de modèle"""
        self.current_template = value
        self.update_preview()
        
    def choose_text_color(self):
        """Ouvre le sélecteur de couleur pour le texte"""
        color = colorchooser.askcolor(title="Choisir la couleur du texte")
        if color[1]:
            self.text_color = color[1]
            self.update_preview()
            
    def choose_background_color(self):
        """Ouvre le sélecteur de couleur pour le fond"""
        color = colorchooser.askcolor(title="Choisir la couleur de fond")
        if color[1]:
            self.background_color = color[1]
            self.update_preview()
            
    def choose_accent_color(self):
        """Ouvre le sélecteur de couleur pour l'accent"""
        color = colorchooser.askcolor(title="Choisir la couleur d'accent")
        if color[1]:
            self.accent_color = color[1]
            self.update_preview()
            
    def update_preview(self):
        """Met à jour l'aperçu de l'affiche"""
        try:
            # Créer l'image de l'affiche
            poster_image = self.create_poster_image()
            
            # Redimensionner pour l'aperçu
            preview_size = (300, 400)
            poster_image = poster_image.resize(preview_size, Image.Resampling.LANCZOS)
            
            # Convertir pour CustomTkinter
            self.preview_image = ctk.CTkImage(
                light_image=poster_image,
                dark_image=poster_image,
                size=preview_size
            )
            
            self.preview_label.configure(image=self.preview_image, text="")
            
        except Exception as e:
            print(f"Erreur lors de la création de l'aperçu: {e}")
            self.preview_label.configure(image=None, text="Erreur dans l'aperçu")
            
    def create_poster_image(self):
        """Crée l'image de l'affiche"""
        # Taille de l'affiche A4 en pixels (300 DPI)
        width, height = 2480, 3508
        
        # Créer l'image
        image = Image.new('RGB', (width, height), color=self.background_color)
        draw = ImageDraw.Draw(image)
        
        # Récupérer les informations
        title = self.event_title_entry.get() or "ÉVÉNEMENT"
        date = self.event_date_entry.get() or "Date à définir"
        time = self.event_time_entry.get() or "Heure à définir"
        location = self.event_location_entry.get() or "Lieu à définir"
        description = self.description_text.get("1.0", "end-1c") or "Description de l'événement"
        contact = self.contact_entry.get() or "Contact à définir"
        
        # Définir les polices (utiliser des polices système)
        try:
            title_font = ImageFont.truetype("arial.ttf", 120)
            subtitle_font = ImageFont.truetype("arial.ttf", 80)
            body_font = ImageFont.truetype("arial.ttf", 60)
            small_font = ImageFont.truetype("arial.ttf", 45)
        except:
            # Fallback vers la police par défaut
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
            body_font = ImageFont.load_default()
            small_font = ImageFont.load_default()
            
        # Appliquer le modèle choisi
        if self.current_template == "moderne":
            self.apply_modern_template(draw, width, height, title, date, time, location, description, contact,
                                     title_font, subtitle_font, body_font, small_font)
        elif self.current_template == "classique":
            self.apply_classic_template(draw, width, height, title, date, time, location, description, contact,
                                      title_font, subtitle_font, body_font, small_font)
        elif self.current_template == "coloré":
            self.apply_colorful_template(draw, width, height, title, date, time, location, description, contact,
                                       title_font, subtitle_font, body_font, small_font)
        else:  # minimaliste
            self.apply_minimal_template(draw, width, height, title, date, time, location, description, contact,
                                      title_font, subtitle_font, body_font, small_font)
            
        return image
        
    def apply_modern_template(self, draw, width, height, title, date, time, location, description, contact,
                            title_font, subtitle_font, body_font, small_font):
        """Applique le modèle moderne"""
        # Bande colorée en haut
        draw.rectangle([0, 0, width, height//8], fill=self.accent_color)
        
        # Titre
        bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = bbox[2] - bbox[0]
        draw.text(((width - title_width) // 2, height//8 + 100), title, 
                 fill=self.text_color, font=title_font)
        
        # Date et heure
        datetime_text = f"📅 {date} • 🕒 {time}"
        bbox = draw.textbbox((0, 0), datetime_text, font=subtitle_font)
        datetime_width = bbox[2] - bbox[0]
        draw.text(((width - datetime_width) // 2, height//8 + 300), datetime_text, 
                 fill=self.accent_color, font=subtitle_font)
        
        # Lieu
        location_text = f"📍 {location}"
        bbox = draw.textbbox((0, 0), location_text, font=body_font)
        location_width = bbox[2] - bbox[0]
        draw.text(((width - location_width) // 2, height//8 + 450), location_text, 
                 fill=self.text_color, font=body_font)
        
        # Description
        y_pos = height//2
        words = description.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = " ".join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=body_font)
            if bbox[2] - bbox[0] <= width - 200:
                current_line.append(word)
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))
            
        for line in lines[:5]:  # Limiter à 5 lignes
            bbox = draw.textbbox((0, 0), line, font=body_font)
            line_width = bbox[2] - bbox[0]
            draw.text(((width - line_width) // 2, y_pos), line, 
                     fill=self.text_color, font=body_font)
            y_pos += 80
            
        # Contact
        contact_text = f"Contact: {contact}"
        bbox = draw.textbbox((0, 0), contact_text, font=small_font)
        contact_width = bbox[2] - bbox[0]
        draw.text(((width - contact_width) // 2, height - 200), contact_text, 
                 fill=self.text_color, font=small_font)
                 
    def apply_classic_template(self, draw, width, height, title, date, time, location, description, contact,
                             title_font, subtitle_font, body_font, small_font):
        """Applique le modèle classique"""
        # Bordure
        border_width = 50
        draw.rectangle([border_width, border_width, width-border_width, height-border_width], 
                      outline=self.text_color, width=10)
        
        # Titre centré
        bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = bbox[2] - bbox[0]
        draw.text(((width - title_width) // 2, 200), title, 
                 fill=self.text_color, font=title_font)
        
        # Ligne décorative
        draw.line([width//4, 350, 3*width//4, 350], fill=self.accent_color, width=5)
        
        # Informations principales
        y_pos = 500
        infos = [f"Date: {date}", f"Heure: {time}", f"Lieu: {location}"]
        
        for info in infos:
            bbox = draw.textbbox((0, 0), info, font=body_font)
            info_width = bbox[2] - bbox[0]
            draw.text(((width - info_width) // 2, y_pos), info, 
                     fill=self.text_color, font=body_font)
            y_pos += 100
            
        # Description
        y_pos += 100
        words = description.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = " ".join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=small_font)
            if bbox[2] - bbox[0] <= width - 300:
                current_line.append(word)
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))
            
        for line in lines[:6]:
            bbox = draw.textbbox((0, 0), line, font=small_font)
            line_width = bbox[2] - bbox[0]
            draw.text(((width - line_width) // 2, y_pos), line, 
                     fill=self.text_color, font=small_font)
            y_pos += 60
            
        # Contact
        contact_text = contact
        bbox = draw.textbbox((0, 0), contact_text, font=small_font)
        contact_width = bbox[2] - bbox[0]
        draw.text(((width - contact_width) // 2, height - 150), contact_text, 
                 fill=self.accent_color, font=small_font)
                 
    def apply_colorful_template(self, draw, width, height, title, date, time, location, description, contact,
                              title_font, subtitle_font, body_font, small_font):
        """Applique le modèle coloré"""
        # Fond dégradé simulé avec des rectangles
        colors = [self.background_color, self.accent_color]
        for i in range(0, height, 50):
            alpha = i / height
            # Simulation d'un dégradé basique
            draw.rectangle([0, i, width, i+50], fill=self.accent_color if i % 100 < 50 else self.background_color)
        
        # Titre avec fond coloré
        bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = bbox[2] - bbox[0]
        title_height = bbox[3] - bbox[1]
        title_x = (width - title_width) // 2
        title_y = 200
        
        # Fond pour le titre
        draw.rectangle([title_x - 50, title_y - 20, title_x + title_width + 50, title_y + title_height + 20], 
                      fill=self.background_color)
        draw.text((title_x, title_y), title, fill=self.text_color, font=title_font)
        
        # Boîtes colorées pour les infos
        y_pos = 500
        infos = [f"📅 {date}", f"🕒 {time}", f"📍 {location}"]
        
        for info in infos:
            bbox = draw.textbbox((0, 0), info, font=body_font)
            info_width = bbox[2] - bbox[0]
            info_height = bbox[3] - bbox[1]
            info_x = (width - info_width) // 2
            
            # Boîte colorée
            draw.rectangle([info_x - 30, y_pos - 10, info_x + info_width + 30, y_pos + info_height + 10], 
                          fill=self.accent_color)
            draw.text((info_x, y_pos), info, fill="white", font=body_font)
            y_pos += 120
            
        # Description
        y_pos += 50
        words = description.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = " ".join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=small_font)
            if bbox[2] - bbox[0] <= width - 200:
                current_line.append(word)
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))
            
        for line in lines[:4]:
            bbox = draw.textbbox((0, 0), line, font=small_font)
            line_width = bbox[2] - bbox[0]
            line_height = bbox[3] - bbox[1]
            line_x = (width - line_width) // 2
            
            # Fond semi-transparent simulé
            draw.rectangle([line_x - 20, y_pos - 5, line_x + line_width + 20, y_pos + line_height + 5], 
                          fill="white")
            draw.text((line_x, y_pos), line, fill=self.text_color, font=small_font)
            y_pos += 60
            
    def apply_minimal_template(self, draw, width, height, title, date, time, location, description, contact,
                             title_font, subtitle_font, body_font, small_font):
        """Applique le modèle minimaliste"""
        # Titre simple
        bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = bbox[2] - bbox[0]
        draw.text(((width - title_width) // 2, 300), title, 
                 fill=self.text_color, font=title_font)
        
        # Ligne fine
        draw.line([width//3, 500, 2*width//3, 500], fill=self.accent_color, width=3)
        
        # Informations alignées à gauche
        x_pos = width // 4
        y_pos = 600
        infos = [date, time, location]
        
        for info in infos:
            draw.text((x_pos, y_pos), info, fill=self.text_color, font=body_font)
            y_pos += 100
            
        # Description simple
        y_pos += 100
        words = description.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = " ".join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=small_font)
            if bbox[2] - bbox[0] <= width // 2:
                current_line.append(word)
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))
            
        for line in lines[:6]:
            draw.text((x_pos, y_pos), line, fill=self.text_color, font=small_font)
            y_pos += 60
            
        # Contact en bas à droite
        contact_text = contact
        bbox = draw.textbbox((0, 0), contact_text, font=small_font)
        contact_width = bbox[2] - bbox[0]
        draw.text((width - contact_width - 100, height - 150), contact_text, 
                 fill=self.text_color, font=small_font)
                 
    def export_image(self):
        """Exporte l'affiche en image"""
        filename = filedialog.asksaveasfilename(
            title="Exporter l'affiche",
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("Tous les fichiers", "*.*")]
        )
        
        if filename:
            try:
                poster_image = self.create_poster_image()
                poster_image.save(filename)
                messagebox.showinfo("Succès", f"Affiche exportée vers {filename}")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de l'export: {e}")
                
    def export_pdf(self):
        """Exporte l'affiche en PDF"""
        filename = filedialog.asksaveasfilename(
            title="Exporter l'affiche en PDF",
            defaultextension=".pdf",
            filetypes=[("PDF", "*.pdf"), ("Tous les fichiers", "*.*")]
        )
        
        if filename:
            try:
                # Créer l'image
                poster_image = self.create_poster_image()
                
                # Sauvegarder temporairement l'image
                temp_image_path = "temp_poster.png"
                poster_image.save(temp_image_path)
                
                # Créer le PDF
                c = canvas.Canvas(filename, pagesize=A4)
                
                # Ajouter l'image au PDF
                img_reader = ImageReader(temp_image_path)
                c.drawImage(img_reader, 0, 0, width=A4[0], height=A4[1])
                
                c.save()
                
                # Supprimer le fichier temporaire
                if os.path.exists(temp_image_path):
                    os.remove(temp_image_path)
                    
                messagebox.showinfo("Succès", f"Affiche exportée en PDF vers {filename}")
                
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de l'export PDF: {e}")
                # Nettoyer le fichier temporaire en cas d'erreur
                if os.path.exists("temp_poster.png"):
                    os.remove("temp_poster.png")
