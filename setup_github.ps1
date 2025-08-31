# Script PowerShell pour partager le projet sur GitHub
# Plateforme IEF Louga - Système de Gestion Éducative

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   PARTAGE PROJET PLATEFORME IEF LOUGA" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Naviguer vers le répertoire du projet
Set-Location "D:\Formations\S3\Projet tutoriel\Projets"

Write-Host "1. Vérification de Git..." -ForegroundColor Yellow
try {
    $gitVersion = git --version
    Write-Host "✅ Git détecté: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERREUR: Git n'est pas installé ou pas dans le PATH" -ForegroundColor Red
    Write-Host "Installez Git depuis: https://git-scm.com/download/win" -ForegroundColor Yellow
    pause
    exit
}

Write-Host ""
Write-Host "2. Configuration Git..." -ForegroundColor Yellow
Write-Host "IMPORTANT: Vérifiez votre configuration Git:" -ForegroundColor Magenta
Write-Host "   git config --global user.name `"Votre Nom`"" -ForegroundColor White
Write-Host "   git config --global user.email `"votre.email@example.com`"" -ForegroundColor White
Write-Host ""

$userName = git config --global user.name
$userEmail = git config --global user.email

if ($userName -and $userEmail) {
    Write-Host "✅ Configuration Git existante:" -ForegroundColor Green
    Write-Host "   Nom: $userName" -ForegroundColor White
    Write-Host "   Email: $userEmail" -ForegroundColor White
} else {
    Write-Host "⚠️  Configuration Git manquante. Configurez avant de continuer." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "3. Initialisation du repository Git..." -ForegroundColor Yellow
git init

Write-Host ""
Write-Host "4. Ajout des fichiers..." -ForegroundColor Yellow
git add .

Write-Host ""
Write-Host "5. Création du commit initial..." -ForegroundColor Yellow
$commitMessage = @"
Initial commit: Plateforme IEF Louga - Système de Gestion Éducative

- Application Flask complète avec interface web
- Gestion des établissements (406 établissements)
- Gestion du personnel enseignant
- Import/Export Excel avec gestion des doublons
- Export PDF, Word, Excel
- Interface d'administration
- Authentification utilisateur
- Base de données SQLite
- Documentation complète
"@

git commit -m $commitMessage

Write-Host ""
Write-Host "6. Configuration de la branche principale..." -ForegroundColor Yellow
git branch -M main

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   ÉTAPES SUIVANTES MANUELLES" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "1. 🌐 Allez sur https://github.com" -ForegroundColor Green
Write-Host "2. 📝 Cliquez sur 'New repository'" -ForegroundColor Green
Write-Host "3. 📋 Nom: plateforme-ief-louga" -ForegroundColor Green
Write-Host "4. 📄 Description: Système de Gestion Éducative pour l'IEF Louga" -ForegroundColor Green
Write-Host "5. 🌍 Laissez 'Public' pour partager facilement" -ForegroundColor Green
Write-Host "6. ❌ NE cochez PAS 'Initialize with README'" -ForegroundColor Red
Write-Host "7. ✅ Cliquez 'Create repository'" -ForegroundColor Green
Write-Host ""

Write-Host "8. 💻 Puis exécutez ces commandes:" -ForegroundColor Yellow
Write-Host "   git remote add origin https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git" -ForegroundColor White
Write-Host "   git push -u origin main" -ForegroundColor White
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   PARTAGE AVEC VOTRE COLLÈGUE" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "📤 Votre collègue pourra cloner le projet avec:" -ForegroundColor Green
Write-Host ""
Write-Host "git clone https://github.com/VOTRE-USERNAME/plateforme-ief-louga.git" -ForegroundColor White
Write-Host "cd plateforme-ief-louga" -ForegroundColor White
Write-Host "python -m venv .venv" -ForegroundColor White
Write-Host ".venv\Scripts\activate" -ForegroundColor White
Write-Host "pip install -r requirements.txt" -ForegroundColor White
Write-Host "cd plateforme_ief_louga" -ForegroundColor White
Write-Host "python run.py" -ForegroundColor White
Write-Host ""

Write-Host "🌐 L'application sera accessible sur: http://127.0.0.1:5000" -ForegroundColor Green
Write-Host "🔐 Connexion: admin / admin123" -ForegroundColor Green
Write-Host ""

Write-Host "✅ Votre projet est prêt à être partagé!" -ForegroundColor Green
Write-Host ""

pause
