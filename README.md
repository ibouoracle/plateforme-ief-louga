# 🎓 Plateforme IEF Louga - Système de Gestion Éducative

## 📋 Description

La Plateforme IEF Louga est un système de gestion éducative développé pour l'Inspection de l'Éducation et de la Formation de Louga. Cette plateforme permet la gestion complète des établissements scolaires et du personnel enseignant avec des fonctionnalités avancées d'import/export de données.

## ✨ Fonctionnalités

### 🏫 Gestion des Établissements
- Import massif depuis fichiers Excel
- Gestion des informations détaillées (localisation, contacts, etc.)
- Recherche et filtrage avancés
- Géolocalisation des établissements

### 👥 Gestion du Personnel
- Import des données personnelles depuis Excel
- Gestion des matricules avec détection des doublons
- Suivi des carrières et affectations
- Informations détaillées (formation, expérience, etc.)

### 📊 Rapports et Analyses
- Export vers multiple formats (PDF, Word, Excel)
- Tableaux de bord interactifs
- Statistiques détaillées
- Rapports personnalisables

### 🔧 Administration
- Interface d'administration complète
- Import/Export de données Excel
- Gestion des utilisateurs
- Configuration système

## 🚀 Installation et Configuration

### Prérequis
- Python 3.8+
- Flask 3.0+
- SQLAlchemy
- Pandas
- openpyxl

### Installation

1. **Cloner le repository**
```bash
git clone https://github.com/[votre-username]/plateforme-ief-louga.git
cd plateforme-ief-louga
```

2. **Créer un environnement virtuel**
```bash
python -m venv .venv
# Sur Windows
.venv\Scripts\activate
# Sur Linux/Mac
source .venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Lancer l'application**
```bash
cd plateforme_ief_louga
python run.py
```

### 🌐 Accès à l'application
- **URL** : http://127.0.0.1:5000
- **Utilisateur par défaut** : admin
- **Mot de passe** : admin123

## 📁 Structure du Projet

```
plateforme-ief-louga/
│
├── plateforme_ief_louga/           # Application Flask principale
│   ├── app/                        # Code de l'application
│   │   ├── models/                 # Modèles de données
│   │   ├── routes/                 # Routes et vues
│   │   ├── templates/              # Templates HTML
│   │   ├── static/                 # Fichiers statiques
│   │   └── utils/                  # Utilitaires (export, etc.)
│   ├── run.py                      # Point d'entrée de l'application
│   └── requirements.txt            # Dépendances Python
│
├── bd.xlsx                         # Données des établissements
├── personnel enseignant 1.xlsx     # Données personnel (fichier 1)
├── personnel enseignant 2.xlsx     # Données personnel (fichier 2)
│
└── README.md                       # Documentation
```

## 🛠️ Technologies Utilisées

- **Backend** : Flask 3.0, SQLAlchemy, Python 3.10
- **Frontend** : HTML5, CSS3, Bootstrap, JavaScript
- **Base de données** : SQLite (développement)
- **Import/Export** : pandas, openpyxl, reportlab, python-docx
- **Authentification** : Flask-Login
- **Formulaires** : Flask-WTF

## 📊 Données

Le projet inclut des données de test :
- **406 établissements** scolaires de la région de Louga
- **Personnel enseignant** avec informations détaillées
- **Structure administrative** complète

## 🔄 Fonctionnalités d'Import/Export

### Import Excel
- Mapping automatique des colonnes
- Détection et gestion des doublons
- Validation des données
- Logging détaillé des opérations

### Export
- **PDF** : Rapports formatés avec graphiques
- **Word** : Documents professionnels
- **Excel** : Données tabulaires pour analyse

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit vos changements (`git commit -am 'Ajout nouvelle fonctionnalité'`)
4. Push vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Créer une Pull Request

## 📝 License

Ce projet est développé pour l'IEF Louga dans le cadre de la modernisation du système éducatif.

## 👨‍💻 Développeur

**Data Analyst International**
- Formation S3 - Projet Tutoriel
- Plateforme de Gestion Éducative

## 📞 Contact

Pour toute question ou support technique, contactez l'équipe de développement.

---

### 🎯 Objectifs du Projet

Ce projet vise à moderniser la gestion éducative en digitalisant :
- Le suivi des établissements scolaires
- La gestion des ressources humaines
- Les processus de reporting
- L'analyse des données éducatives

**Version** : 1.0.0  
**Date** : Août 2025
