#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Application principale Flask - Plateforme IEF Louga
Data Analyst International
"""

import os
from app import create_app

# Créer l'application Flask
app = create_app()

if __name__ == '__main__':
    # Configuration pour le développement
    debug_mode = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '127.0.0.1')
    
    print("🚀 Démarrage de la Plateforme IEF Louga")
    print("=" * 50)
    print(f"🌐 URL: http://{host}:{port}")
    print(f"🔧 Mode debug: {debug_mode}")
    print("=" * 50)
    print("📋 Fonctionnalités disponibles:")
    print("   • Tableau de bord interactif")
    print("   • Gestion des établissements")
    print("   • Gestion du personnel")
    print("   • Rapports et analyses")
    print("   • Recherche globale")
    print("   • Export de données")
    print("=" * 50)
    print("🔐 Connexion:")
    print("   Utilisateur: admin")
    print("   Mot de passe: admin123")
    print("=" * 50)
    
    # Lancer l'application
    app.run(
        host=host,
        port=port,
        debug=debug_mode,
        threaded=True
    )
