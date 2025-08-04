# Modifications essentielles pour l'application du Comité Social

Cette pull request contient uniquement les modifications essentielles pour le bon fonctionnement de l'application.

## Correctifs des problèmes d'affichage

### 1. Correction de l'affichage des étiquettes des champs dans les formulaires

Les étiquettes des champs étaient masquées par les champs de saisie car ils étaient placés au même emplacement dans la grille. Nous avons modifié la méthode `create_form_field` dans tous les modules pour placer l'étiquette dans la colonne 0 et le champ dans la colonne 1.

Fichiers modifiés :
- `modules/event_planner.py`
- `modules/availability_poll.py`
- `modules/poster_generator.py`
- `modules/activity_registration.py`
- `modules/lunch_ordering.py`
- `modules/carpooling.py`

### 2. Mise à jour de la configuration des colonnes de grille

Pour que les champs de formulaire s'affichent correctement avec leurs étiquettes, nous avons mis à jour la configuration des colonnes de grille dans tous les modules.

Fichiers modifiés :
- `modules/event_planner.py`
- `modules/availability_poll.py`
- `modules/poster_generator.py`
- `modules/activity_registration.py`
- `modules/lunch_ordering.py`
- `modules/carpooling.py`

### 3. Correction de l'erreur de syntaxe dans lunch_ordering.py

Une erreur de syntaxe dans les importations de `lunch_ordering.py` empêchait l'application de fonctionner. Nous avons corrigé cette erreur.

### 4. Amélioration du bouton "Publier l'offre" dans le module de covoiturage

Le bouton "Publier l'offre" a été repositionné à côté de la zone de commentaires pour une meilleure expérience utilisateur.

## Fichiers à inclure dans la pull request

1. `modules/event_planner.py`
2. `modules/availability_poll.py`
3. `modules/poster_generator.py`
4. `modules/activity_registration.py`
5. `modules/lunch_ordering.py`
6. `modules/carpooling.py`
