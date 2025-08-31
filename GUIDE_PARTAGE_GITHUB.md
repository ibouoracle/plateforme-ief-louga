# 🚀 Guide de Partage GitHub - Plateforme IEF Louga

## 📋 Instructions Complètes pour Partager votre Projet

### Étape 1: Préparer le Repository Local

Votre projet est déjà prêt avec :
- ✅ Code source complet
- ✅ Documentation (README.md)
- ✅ Configuration (.gitignore, requirements.txt)
- ✅ Données de test

### Étape 2: Créer le Repository sur GitHub

1. **Aller sur GitHub**
   - Ouvrez https://github.com
   - Connectez-vous à votre compte

2. **Créer un nouveau repository**
   - Cliquez sur le bouton vert "New" ou "New repository"
   - **Nom** : `plateforme-ief-louga`
   - **Description** : `Système de Gestion Éducative pour l'IEF Louga - Application Flask complète`
   - **Visibilité** : Public (pour partager facilement)
   - **❌ NE PAS cocher** "Initialize with README" (nous en avons déjà un)
   - Cliquez sur "Create repository"

### Étape 3: Commandes Git à Exécuter

Après création du repository, GitHub vous donnera des commandes. Exécutez dans l'ordre :

```bash
# Naviguer vers votre projet
cd "D:\Formations\S3\Projet tutoriel\Projets"

# Initialiser Git (si pas déjà fait)
git init

# Configurer Git (remplacez par vos vraies informations)
git config --global user.name "Votre Nom"
git config --global user.email "votre.email@example.com"

# Ajouter tous les fichiers
git add .

# Créer le commit initial
git commit -m "Initial commit: Plateforme IEF Louga - Système de Gestion Éducative"

# Configurer la branche principale
git branch -M main

# Connecter au repository GitHub (remplacez VOTRE-USERNAME)
git remote add origin https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git

# Pousser le code vers GitHub
git push -u origin main
```

### Étape 4: Vérifier le Partage

Votre projet sera accessible à :
`https://github.com/VOTRE-USERNAME/plateforme-ief-louga`

## 🤝 Instructions pour votre Collègue

### Installation et Utilisation

Votre collègue peut cloner et utiliser le projet ainsi :

```bash
# 1. Cloner le repository
git clone https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git
cd plateforme-ief-louga

# 2. Créer un environnement virtuel Python
python -m venv .venv

# 3. Activer l'environnement virtuel
# Sur Windows :
.venv\Scripts\activate
# Sur Linux/Mac :
source .venv/bin/activate

# 4. Installer les dépendances
pip install -r requirements.txt

# 5. Lancer l'application
cd plateforme_ief_louga
python run.py
```

### Accès à l'Application

- **URL** : http://127.0.0.1:5000
- **Utilisateur** : admin
- **Mot de passe** : admin123

## 📦 Contenu du Repository

Le repository contient :

### 🏗️ Application Flask
- Code source complet de la Plateforme IEF Louga
- Interface web moderne et responsive
- Système d'authentification

### 📊 Fonctionnalités Principales
- **Gestion des Établissements** : 406 établissements pré-chargés
- **Gestion du Personnel** : Import Excel avec gestion des doublons
- **Rapports** : Export PDF, Word, Excel
- **Administration** : Interface complète d'admin

### 📁 Structure des Fichiers
```
plateforme-ief-louga/
├── plateforme_ief_louga/          # Application Flask
│   ├── app/                       # Code principal
│   ├── run.py                     # Point d'entrée
│   └── requirements.txt           # Dépendances
├── bd.xlsx                        # Données établissements
├── personnel enseignant 1.xlsx    # Données personnel
├── personnel enseignant 2.xlsx    # Données personnel
├── README.md                      # Documentation
├── .gitignore                     # Configuration Git
└── requirements.txt               # Dépendances globales
```

## 🔧 Fonctionnalités Techniques

### Import/Export
- **Import Excel** : Mapping automatique des colonnes
- **Export PDF** : Rapports avec graphiques
- **Export Word** : Documents professionnels
- **Export Excel** : Données pour analyse

### Base de Données
- SQLite (développement)
- Modèles SQLAlchemy
- Migration automatique

### Interface
- Bootstrap responsive
- Tableaux de bord interactifs
- Recherche et filtrage avancés

## 🎯 Prochaines Étapes

Après le partage, vous et votre collègue pouvez :

1. **Collaborer** sur le développement
2. **Ajouter** de nouvelles fonctionnalités
3. **Améliorer** l'interface utilisateur
4. **Étendre** les capacités d'import/export
5. **Déployer** en production

## 📞 Support

Pour toute question sur l'utilisation ou l'installation, référez-vous à la documentation complète dans le README.md du projet.

---

**Projet développé dans le cadre de la Formation S3 - Projet Tutoriel**  
**Plateforme de Gestion Éducative - IEF Louga**
