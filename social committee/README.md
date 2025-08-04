# Application Comité Social

Une application complète de gestion du comité social avec interface CustomTkinter.

## 🎯 Fonctionnalités

### 📅 Organisation d'événements

#### Planificateur d'événements
- Interface pour créer un événement (titre, date, lieu, description)
- Gestion des inscriptions avec limite de places
- Export CSV de la liste des inscrits
- Affichage des statistiques d'inscription

#### Outil de sondage de disponibilité (style Doodle)
- Création de sondages avec plusieurs options de dates/heures
- Interface simple pour voter sur ses disponibilités
- Résumé visuel avec graphiques (barres, pourcentages)
- Gestion des participants et historique des votes

#### Générateur d'affiches et d'invitations
- Sélection de modèles prédéfinis (moderne, classique, coloré, minimaliste)
- Personnalisation des couleurs et textes
- Aperçu en temps réel
- Export en image (PNG, JPEG) ou PDF

### 🍕 Logistique & inscriptions

#### Gestion des inscriptions à une activité
- Interface simple : nom + choix d'activité
- Affichage du nombre de places restantes
- Possibilité de s'inscrire à plusieurs événements
- Gestion des commentaires et informations de contact

#### App de commande de lunch / repas
- Création et gestion du menu du jour/semaine
- Interface de commande avec sélection des plats
- Calcul automatique des prix
- Génération d'un tableau récapitulatif par jour
- Export des commandes et statistiques

#### Application de covoiturage entre collègues
- Système d'offres et de recherches de trajets
- Gestion des horaires et jours de la semaine
- Filtres par jour, direction et type
- Carte simplifiée avec points de départ/arrivée
- Informations de contact et système de matching

## 🚀 Installation et lancement

### Prérequis
- Python 3.11 ou plus récent
- Environnement virtuel configuré

### Installation des dépendances
Les packages suivants sont installés automatiquement :
- `customtkinter` - Interface utilisateur moderne
- `pillow` - Traitement d'images pour les affiches
- `matplotlib` - Graphiques pour les sondages
- `reportlab` - Génération de PDF
- `pandas` - Manipulation de données (si nécessaire)

### Lancement de l'application
```bash
python main.py
```

## 📁 Structure du projet

```
social committee/
│
├── main.py                    # Fichier principal de l'application
├── data/                      # Dossier de données (créé automatiquement)
│   └── app_data.json         # Fichier de sauvegarde des données
│
└── modules/                   # Modules de l'application
    ├── __init__.py
    ├── event_planner.py       # Planificateur d'événements
    ├── availability_poll.py   # Sondages de disponibilité
    ├── poster_generator.py    # Générateur d'affiches
    ├── activity_registration.py # Gestion des inscriptions
    ├── lunch_ordering.py      # Commande de repas
    └── carpooling.py         # Covoiturage
```

## 💾 Sauvegarde des données

L'application sauvegarde automatiquement toutes les données dans le fichier `data/app_data.json`. Ce fichier contient :
- Les événements créés
- Les sondages et leurs réponses
- Les activités et inscriptions
- Les menus et commandes de repas
- Les offres et recherches de covoiturage

## 🎨 Personnalisation

### Thèmes d'affiches
L'application propose 4 modèles d'affiches :
- **Moderne** : Design épuré avec bande colorée
- **Classique** : Style traditionnel avec bordures
- **Coloré** : Design vibrant avec effets visuels
- **Minimaliste** : Design simple et élégant

### Configuration des couleurs
- Couleur du texte
- Couleur de fond
- Couleur d'accent

## 📊 Fonctionnalités d'export

### Événements
- Export CSV des listes d'inscrits
- Informations complètes des participants

### Sondages
- Graphiques de résultats (matplotlib)
- Export des statistiques de participation

### Repas
- Export CSV des commandes par jour
- Récapitulatifs par plat avec statistiques

### Affiches
- Export en format image (PNG, JPEG)
- Export en PDF haute qualité

## 🔧 Utilisation

### Navigation
Utilisez le menu latéral pour accéder aux différentes fonctionnalités :
1. **Organisation d'événements** - Partie supérieure du menu
2. **Logistique & inscriptions** - Partie inférieure du menu

### Sauvegarde
Cliquez sur le bouton "💾 Sauvegarder" dans le menu latéral pour sauvegarder manuellement les données.

### Gestion des données
- Toutes les modifications sont automatiquement sauvegardées
- Les données persistent entre les sessions
- Possibilité d'export pour archivage ou partage

## 🐛 Dépannage

### Problèmes courants
1. **L'application ne démarre pas** : Vérifiez que Python 3.11+ est installé
2. **Erreur de modules** : Assurez-vous que toutes les dépendances sont installées
3. **Problème de sauvegarde** : Vérifiez les permissions d'écriture dans le dossier

### Logs d'erreur
Les erreurs sont affichées dans des boîtes de dialogue pour faciliter le débogage.

## 🆘 Support

Pour toute question ou problème :
1. Vérifiez ce README
2. Consultez les messages d'erreur affichés
3. Vérifiez la structure des fichiers et dossiers

## 📝 Notes de développement

### Architecture
- Interface principale avec onglets CustomTkinter
- Système modulaire avec séparation des fonctionnalités
- Sauvegarde JSON pour la persistance des données
- Gestion d'erreurs avec messages utilisateur

### Extensions possibles
- Intégration d'une vraie carte pour le covoiturage
- Notifications par email
- Synchronisation cloud
- Interface web complémentaire
- Système de permissions utilisateurs

---

**Version** : 1.0
**Développé avec** : Python, CustomTkinter, Pillow, Matplotlib, ReportLab
