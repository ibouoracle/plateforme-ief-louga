# Plateforme IEF Louga 🏫

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Description

**Plateforme IEF Louga** est un système de gestion éducative professionnel développé pour l'Inspection de l'Éducation et de la Formation de Louga, Sénégal. Cette application web moderne permet la gestion complète des établissements scolaires et du personnel éducatif.

### 🌟 Fonctionnalités Principales

- 📊 **Tableau de bord interactif** avec statistiques en temps réel
- 🏫 **Gestion des établissements** (769 établissements recensés)
- 👥 **Gestion du personnel** (2,883 membres du personnel)
- 📈 **Rapports et analyses** avec graphiques dynamiques
- 🔍 **Recherche globale** intelligente
- 📤 **Export de données** (Excel, PDF)
- 🔐 **Authentification** sécurisée
- 📱 **Interface responsive** (mobile-friendly)

## 🚀 Installation

### Prérequis

- Python 3.13+
- pip (gestionnaire de paquets Python)
- Git

### Étapes d'installation

1. **Cloner le projet**
```bash
git clone <url-du-repo>
cd plateforme_ief_louga
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Migrer les données**
```bash
python migration_donnees.py
```

5. **Lancer l'application**
```bash
python run.py
```

6. **Accéder à l'application**
   - URL: http://127.0.0.1:5000
   - Utilisateur: `admin`
   - Mot de passe: `admin123`

## 📁 Structure du Projet

```
plateforme_ief_louga/
├── app/                          # Application Flask
│   ├── __init__.py              # Factory de l'application
│   ├── models/                  # Modèles de données
│   │   ├── user.py             # Modèle utilisateur
│   │   ├── etablissement.py    # Modèle établissement
│   │   └── personnel.py        # Modèle personnel
│   ├── routes/                  # Routes de l'application
│   │   ├── main.py             # Routes principales
│   │   ├── auth.py             # Authentification
│   │   ├── etablissements.py   # Gestion établissements
│   │   ├── personnel.py        # Gestion personnel
│   │   ├── rapports.py         # Rapports et analyses
│   │   └── api.py              # API REST
│   └── templates/               # Templates HTML
│       ├── base.html           # Template de base
│       ├── dashboard.html      # Tableau de bord
│       ├── auth/               # Templates authentification
│       ├── etablissements/     # Templates établissements
│       ├── personnel/          # Templates personnel
│       └── rapports/           # Templates rapports
├── requirements.txt             # Dépendances Python
├── migration_donnees.py         # Script de migration
├── run.py                      # Point d'entrée principal
└── README.md                   # Documentation
```

## 🛠️ Technologies Utilisées

### Backend
- **Flask 3.0** - Framework web Python
- **SQLAlchemy** - ORM pour base de données
- **Flask-Login** - Gestion de sessions
- **SQLite** - Base de données (développement)
- **Pandas** - Analyse de données
- **OpenPyXL** - Traitement fichiers Excel

### Frontend
- **Bootstrap 5.3** - Framework CSS
- **Chart.js** - Graphiques interactifs
- **Font Awesome** - Icônes
- **JavaScript ES6** - Interactivité

### Design
- **Glassmorphism** - Effets visuels modernes
- **Animations CSS** - Transitions fluides
- **Responsive Design** - Compatible mobile/tablette

## 📊 Données

La plateforme gère les données suivantes :

### Établissements (769 total)
- 🏫 **Types** : Écoles primaires, Collèges, Lycées, Universités
- 📍 **Localisation** : 45 communes couvertes
- 📞 **Contact** : 67.3% avec informations de contact
- 🏛️ **Statut** : Public/Privé

### Personnel (2,883 total)
- 👨‍🏫 **Enseignants** : 72.8% du personnel
- 👩‍💼 **Administratif** : 15.6% du personnel
- 🔧 **Support** : 11.6% du personnel
- 📊 **Répartition** : Équilibre hommes/femmes
- 📅 **Âge moyen** : 42.5 ans

## 🎨 Captures d'Écran

### Tableau de Bord
- Vue d'ensemble avec KPI
- Graphiques interactifs
- Statistiques en temps réel

### Gestion des Établissements
- Liste avec filtres avancés
- Formulaires de saisie
- Export de données

### Rapports et Analyses
- Graphiques dynamiques
- Analyses comparatives
- Export PDF/Excel

## 🔐 Sécurité

- Authentification avec hashage des mots de passe
- Sessions sécurisées avec Flask-Login
- Protection CSRF
- Validation des données côté serveur
- Contrôle d'accès par rôles

## 📈 Performance

- Pagination intelligente des grandes listes
- Requêtes optimisées avec SQLAlchemy
- Cache côté client pour les graphiques
- Chargement asynchrone des données

## 🌍 Déploiement

### Production recommandée
- **Serveur** : Gunicorn + Nginx
- **Base de données** : PostgreSQL
- **Platform** : Ubuntu Server / Docker
- **Monitoring** : Logs structurés

### Variables d'environnement
```bash
FLASK_ENV=production
DATABASE_URL=postgresql://...
SECRET_KEY=votre-clé-secrète
```

## 👨‍💻 Développement

### Lancer en mode développement
```bash
export FLASK_DEBUG=True
python run.py
```

### Tests
```bash
pytest
```

### Linting
```bash
flake8 app/
```

## 📝 Fonctionnalités Avancées

### API REST
- `/api/stats/dashboard` - Statistiques du tableau de bord
- `/api/etablissements` - CRUD établissements
- `/api/personnel` - CRUD personnel
- `/api/search/global` - Recherche globale

### Export de Données
- Format Excel avec mise en forme
- Rapports PDF personnalisés
- Filtres et paramètres avancés

### Recherche
- Recherche intelligente multi-critères
- Suggestions en temps réel
- Historique des recherches

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add some AmazingFeature'`)
4. Push sur la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 License

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👨‍🔬 Auteur

**Data Analyst International**
- 📧 Email: contact@analyst-international.com
- 🌐 Website: www.analyst-international.com
- 💼 LinkedIn: linkedin.com/in/data-analyst-international

## 🙏 Remerciements

- **IEF Louga** pour la confiance accordée
- **Communauté Flask** pour l'excellent framework
- **Bootstrap Team** pour les composants UI
- **Chart.js** pour les graphiques interactifs

---

**Développé avec ❤️ pour l'éducation sénégalaise**

*Plateforme IEF Louga - Modernisation de la gestion éducative*
