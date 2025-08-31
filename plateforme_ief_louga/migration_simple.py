#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de migration simplifié - Plateforme IEF Louga
"""

print("🚀 Démarrage de la migration des données...")

import sqlite3
from werkzeug.security import generate_password_hash
from datetime import datetime
import os

def create_database():
    """Créer la base de données avec les tables nécessaires"""
    print("📊 Création de la base de données...")
    
    # Supprimer l'ancienne base si elle existe
    if os.path.exists('plateforme_ief_louga.db'):
        os.remove('plateforme_ief_louga.db')
        print("🗑️ Ancienne base de données supprimée")
    
    # Créer la nouvelle base
    conn = sqlite3.connect('plateforme_ief_louga.db')
    cursor = conn.cursor()
    
    # Table users
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(80) UNIQUE NOT NULL,
            email VARCHAR(120) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            role VARCHAR(50) NOT NULL DEFAULT 'user',
            is_active BOOLEAN NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("✅ Table 'users' créée")
    
    # Table etablissement
    cursor.execute('''
        CREATE TABLE etablissement (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom VARCHAR(200) NOT NULL,
            type_etablissement VARCHAR(100),
            statut VARCHAR(50),
            commune VARCHAR(100),
            coordonnees_gps TEXT,
            contact_directeur VARCHAR(150),
            telephone VARCHAR(20),
            nombre_eleves INTEGER,
            nombre_enseignants INTEGER,
            date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("✅ Table 'etablissement' créée")
    
    # Table personnel
    cursor.execute('''
        CREATE TABLE personnel (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prenom VARCHAR(100) NOT NULL,
            nom VARCHAR(100) NOT NULL,
            fonction VARCHAR(100),
            etablissement VARCHAR(200),
            age INTEGER,
            sexe VARCHAR(10),
            telephone VARCHAR(20),
            email VARCHAR(120),
            date_prise_service DATE,
            date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("✅ Table 'personnel' créée")
    
    # Créer l'utilisateur admin
    admin_password = generate_password_hash('admin123')
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, role, is_active, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', ('admin', 'admin@ief-louga.sn', admin_password, 'admin', True, datetime.now()))
    
    print("👤 Utilisateur administrateur créé:")
    print("   - Nom d'utilisateur: admin")
    print("   - Mot de passe: admin123")
    print("   - Email: admin@ief-louga.sn")
    
    # Valider les changements
    conn.commit()
    conn.close()
    
    print("✅ Migration terminée avec succès!")
    print(f"📁 Base de données créée: plateforme_ief_louga.db")
    
if __name__ == "__main__":
    try:
        create_database()
    except Exception as e:
        print(f"❌ Erreur lors de la migration: {e}")
        import traceback
        traceback.print_exc()
