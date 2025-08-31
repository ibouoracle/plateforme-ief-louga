# 🚀 PARTAGE GITHUB - ÉTAPES SIMPLES

## ⚡ MÉTHODE RAPIDE

### 1. Exécuter le script automatique
- Double-cliquez sur `partager_github.bat` dans votre répertoire projet
- Suivez les instructions affichées

### 2. Créer le repository GitHub
1. Allez sur **https://github.com**
2. Cliquez **"New repository"** (bouton vert)
3. **Nom** : `plateforme-ief-louga`
4. **Description** : `Système de Gestion Éducative IEF Louga`
5. **Public** ✅ (pour partager facilement)
6. **Initialize with README** ❌ (ne pas cocher)
7. Cliquez **"Create repository"**

### 3. Connecter et pousser (dans le terminal)
```bash
git remote add origin https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git
git push -u origin main
```

## 🎯 RÉSULTAT

Votre projet sera disponible sur :
`https://github.com/VOTRE-USERNAME/plateforme-ief-louga`

## 👥 PARTAGE AVEC COLLÈGUE

Envoyez-lui le lien GitHub. Il pourra cloner avec :
```bash
git clone https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git
cd plateforme-ief-louga
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd plateforme_ief_louga
python run.py
```

## 🌐 ACCÈS APPLICATION
- URL : http://127.0.0.1:5000
- Login : admin
- Password : admin123

## ✅ VOTRE PROJET INCLUT
- Application Flask complète
- 406 établissements pré-chargés
- Import/Export Excel
- Export PDF, Word, Excel
- Interface d'administration
- Documentation complète
