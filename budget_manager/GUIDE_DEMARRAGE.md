# 🚀 Guide de Démarrage Rapide

## Installation et Lancement

### 1. Installation Automatique (Recommandé)
```bash
# Double-cliquez sur install.bat
# Ou dans un terminal PowerShell :
.\install.bat
```

### 2. Installation Manuelle
```bash
# Installer les dépendances
pip install -r requirements.txt

# Tester l'installation
python test_app.py

# Lancer l'application
python main.py
```

### 3. Lancement Rapide
```bash
# Double-cliquez sur start.bat
# Ou :
python main.py
```

## Premiers Pas

### 🎯 Objectif : Commencer à utiliser votre gestionnaire de budget en 5 minutes

#### Étape 1: Générer des données de démonstration (optionnel)
```bash
python demo_data.py
# Choisir l'option 1 pour générer des données d'exemple
```

#### Étape 2: Lancer l'application
```bash
python main.py
```

#### Étape 3: Ajouter votre première transaction
1. Cliquez sur "➕ Nouvelle Transaction"
2. Remplissez le formulaire :
   - **Type** : Revenu ou Dépense
   - **Date** : Format YYYY-MM-DD (ex: 2024-08-04)
   - **Montant** : Montant en euros (ex: 50.00)
   - **Description** : Description de la transaction
   - **Catégorie** : Choisissez dans la liste
3. Cliquez "💾 Enregistrer"

#### Étape 4: Explorer les fonctionnalités
- **📊 Graphiques** : Visualisez vos données
- **🏷️ Catégories** : Gérez vos catégories
- **📤 Exporter Excel** : Sauvegardez vos données
- **📥 Importer Excel** : Importez des données existantes

## Fonctionnalités Essentielles

### 💰 Gestion des Transactions
- **Ajouter** : ➕ Nouvelle Transaction
- **Éditer** : Double-clic sur une transaction
- **Supprimer** : Clic droit → Supprimer
- **Dupliquer** : Clic droit → Dupliquer

### 🔍 Filtrage et Recherche
- **Par date** : Définissez une période
- **Par catégorie** : Filtrez par type de dépense/revenu
- **Combiné** : Utilisez plusieurs filtres ensemble

### 📊 Analyse et Statistiques
- **Vue d'ensemble** : Solde, revenus, dépenses
- **Par catégories** : Répartition détaillée
- **Évolution** : Tendances dans le temps
- **Top catégories** : Vos principales dépenses

### 📁 Import/Export
- **Export Excel** : Toutes vos données dans un fichier Excel
- **Import Excel** : Importez depuis un fichier existant
- **Template** : Téléchargez un modèle pour l'import

## Conseils pour Bien Commencer

### 🎯 Organisation
1. **Catégorisez systématiquement** vos transactions
2. **Utilisez des descriptions claires** et précises
3. **Saisissez régulièrement** vos dépenses (quotidien ou hebdomadaire)
4. **Exportez mensuellement** vos données pour sauvegarde

### 📊 Analyse
1. **Consultez les graphiques** chaque semaine
2. **Identifiez vos principales dépenses**
3. **Surveillez l'évolution de votre solde**
4. **Utilisez les filtres** pour des analyses précises

### 🛠️ Personnalisation
1. **Ajoutez vos propres catégories** si nécessaire
2. **Personnalisez les couleurs** des catégories
3. **Adaptez les périodes d'analyse** à vos besoins

## Format des Données

### Transactions
- **Date** : YYYY-MM-DD (ex: 2024-08-04)
- **Montant** : Nombre positif (ex: 25.50)
- **Type** : Automatique selon la catégorie choisie
- **Description** : Texte libre (ex: "Courses supermarché")

### Import Excel
Colonnes requises :
- **Date** : Format YYYY-MM-DD
- **Description** : Texte de la transaction
- **Catégorie** : Nom d'une catégorie existante
- **Montant** : Positif pour revenus, négatif pour dépenses

## Raccourcis Utiles

### Interface
- **Entrée** : Valider un formulaire
- **Échap** : Annuler/Fermer
- **Double-clic** : Éditer une transaction
- **Clic droit** : Menu contextuel

### Navigation
- **F5** : Actualiser les données
- **Ctrl+N** : Nouvelle transaction (si disponible)
- **Ctrl+E** : Export (si disponible)

## Résolution de Problèmes

### L'application ne se lance pas
1. Vérifiez que Python est installé : `python --version`
2. Installez les dépendances : `pip install -r requirements.txt`
3. Testez l'installation : `python test_app.py`

### Erreurs d'import Excel
1. Vérifiez le format des dates (YYYY-MM-DD)
2. Assurez-vous que les catégories existent
3. Utilisez le template fourni comme référence

### Problèmes d'affichage
1. Vérifiez que tkinter est installé (inclus avec Python)
2. Mettez à jour matplotlib : `pip install --upgrade matplotlib`
3. Redémarrez l'application

## Support et Aide

### Documentation
- **README.md** : Documentation complète
- **test_app.py** : Tests de fonctionnement
- **demo_data.py** : Génération de données d'exemple

### Fichiers de Configuration
- **requirements.txt** : Liste des dépendances
- **.gitignore** : Fichiers à ignorer dans Git
- **budget_data.db** : Base de données SQLite (créé automatiquement)

---

**🎉 Félicitations !** Votre gestionnaire de budget est prêt à l'emploi.

**💡 Conseil final** : Commencez petit, soyez régulier, et laissez l'application vous aider à mieux comprendre vos finances !

---

*Créé avec ❤️ pour vous aider à gérer votre budget personnel*
