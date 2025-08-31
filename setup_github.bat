@echo off
echo ========================================
echo   PARTAGE PROJET PLATEFORME IEF LOUGA
echo ========================================
echo.

cd /d "D:\Formations\S3\Projet tutoriel\Projets"

echo 1. Verification de Git...
git --version
if errorlevel 1 (
    echo ERREUR: Git n'est pas installe ou pas dans le PATH
    pause
    exit /b 1
)

echo.
echo 2. Initialisation du repository Git...
git init

echo.
echo 3. Configuration Git (remplacez par vos informations)...
echo IMPORTANT: Configurez votre nom et email Git avant de continuer:
echo git config --global user.name "Votre Nom"
echo git config --global user.email "votre.email@example.com"
echo.

echo 4. Ajout des fichiers...
git add .

echo.
echo 5. Creation du commit initial...
git commit -m "Initial commit: Plateforme IEF Louga - Systeme de Gestion Educative

- Application Flask complete avec interface web
- Gestion des etablissements (406 etablissements)
- Gestion du personnel enseignant  
- Import/Export Excel avec gestion des doublons
- Export PDF, Word, Excel
- Interface d'administration
- Authentification utilisateur
- Base de donnees SQLite
- Documentation complete"

echo.
echo 6. Configuration de la branche principale...
git branch -M main

echo.
echo ========================================
echo   ETAPES SUIVANTES MANUELLES
echo ========================================
echo.
echo 1. Allez sur https://github.com
echo 2. Cliquez sur "New repository"
echo 3. Nom: plateforme-ief-louga
echo 4. Description: Systeme de Gestion Educative pour l'IEF Louga
echo 5. Laissez Public pour partager facilement
echo 6. NE cochez PAS "Initialize with README"
echo 7. Cliquez "Create repository"
echo.
echo 8. Puis executez ces commandes:
echo    git remote add origin https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git
echo    git push -u origin main
echo.
echo ========================================
echo   PARTAGE AVEC VOTRE COLLEGUE
echo ========================================
echo.
echo Votre collegue pourra cloner le projet avec:
echo git clone https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git
echo cd plateforme-ief-louga
echo python -m venv .venv
echo .venv\Scripts\activate
echo pip install -r requirements.txt
echo cd plateforme_ief_louga
echo python run.py
echo.
pause
