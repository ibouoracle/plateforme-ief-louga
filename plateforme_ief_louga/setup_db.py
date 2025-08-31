#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de migration directe - à exécuter une seule fois
"""

from app import create_app, db
from app.models.user import User
from werkzeug.security import generate_password_hash
import os

def setup_database():
    """Configuration et initialisation de la base de données"""
    app = create_app()
    
    with app.app_context():
        # Supprimer toutes les tables existantes
        db.drop_all()
        print("🗑️ Tables existantes supprimées")
        
        # Créer toutes les tables
        db.create_all()
        print("📊 Tables créées avec succès")
        
        # Vérifier si l'utilisateur admin existe déjà
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            # Créer l'utilisateur administrateur
            admin_user = User(
                username='admin',
                email='admin@ief-louga.sn',
                password_hash=generate_password_hash('admin123'),
                role='admin',
                is_active=True
            )
            db.session.add(admin_user)
            db.session.commit()
            print("👤 Utilisateur administrateur créé:")
            print("   - Username: admin")
            print("   - Password: admin123")
        else:
            print("👤 Utilisateur administrateur existe déjà")
        
        print("✅ Configuration de la base de données terminée!")

if __name__ == "__main__":
    setup_database()
