@echo off
chcp 65001 >nul
echo.
echo =====================================
echo   PARTAGE GITHUB - PLATEFORME IEF
echo =====================================
echo.

cd /d "D:\Formations\S3\Projet tutoriel\Projets"

echo Répertoire actuel:
cd
echo.

echo 1. Vérification de Git...
git --version
if errorlevel 1 (
    echo ERREUR: Git non installé. Téléchargez sur: https://git-scm.com/download/win
    pause
    exit
)

echo.
echo 2. Initialisation du repository...
git init

echo.
echo 3. Ajout des fichiers...
git add .

echo.
echo 4. Commit initial...
git commit -m "Initial commit: Plateforme IEF Louga - Système de Gestion Éducative"

echo.
echo 5. Configuration branche main...
git branch -M main

echo.
echo =====================================
echo   ÉTAPES SUIVANTES
echo =====================================
echo.
echo 1. Allez sur: https://github.com
echo 2. Créez un nouveau repository
echo 3. Nom: plateforme-ief-louga
echo 4. Description: Système de Gestion Éducative IEF Louga
echo 5. Public (pour partager)
echo 6. NE PAS cocher "Initialize with README"
echo 7. Créer le repository
echo.
echo 8. Puis exécutez:
echo    git remote add origin https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git
echo    git push -u origin main
echo.
echo ✅ Votre projet sera alors partagé sur GitHub!
echo.
pause
