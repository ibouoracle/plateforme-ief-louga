#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de migration des données Excel vers SQLite
Plateforme IEF Louga - Data Analyst International
"""

print("🚀 Démarrage du script de migration des données...")

import sys
import pandas as pd
import sqlite3
from datetime import datetime
import numpy as np
from pathlib import Path
import logging

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('migration.log'),
        logging.StreamHandler()
    ]
)

class MigrateurDonnees:
    def __init__(self, chemin_db='plateforme_ief_louga.db'):
        """Initialiser le migrateur avec la base de données"""
        self.chemin_db = chemin_db
        self.conn = None
        
    def connecter_db(self):
        """Établir la connexion à la base de données"""
        try:
            self.conn = sqlite3.connect(self.chemin_db)
            logging.info(f"Connexion établie avec {self.chemin_db}")
            return True
        except Exception as e:
            logging.error(f"Erreur de connexion à la base: {e}")
            return False
    
    def creer_tables(self):
        """Créer les tables de la base de données"""
        try:
            cursor = self.conn.cursor()
            
            # Table des utilisateurs
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username VARCHAR(80) UNIQUE NOT NULL,
                    email VARCHAR(200) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    prenom VARCHAR(100),
                    nom VARCHAR(100),
                    role VARCHAR(50) DEFAULT 'consultant',
                    is_active BOOLEAN DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP
                )
            ''')
            
            # Table des établissements
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS etablissement (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom VARCHAR(200) NOT NULL,
                    type_etablissement VARCHAR(100),
                    directeur VARCHAR(150),
                    commune VARCHAR(100),
                    telephone VARCHAR(20),
                    email VARCHAR(120),
                    adresse TEXT,
                    statut VARCHAR(50),
                    observations TEXT,
                    date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    date_modification TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Table du personnel
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS personnel (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom VARCHAR(100) NOT NULL,
                    prenom VARCHAR(100) NOT NULL,
                    genre VARCHAR(10),
                    date_naissance DATE,
                    age INTEGER,
                    fonction VARCHAR(100),
                    lieu_service VARCHAR(150),
                    telephone VARCHAR(20),
                    email VARCHAR(120),
                    adresse TEXT,
                    etablissement_id INTEGER,
                    date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    date_modification TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (etablissement_id) REFERENCES etablissement (id)
                )
            ''')
            
            self.conn.commit()
            logging.info("Tables créées avec succès")
            return True
            
        except Exception as e:
            logging.error(f"Erreur lors de la création des tables: {e}")
            return False
    
    def nettoyer_donnees_etablissement(self, df):
        """Nettoyer et standardiser les données des établissements"""
        df_clean = df.copy()
        
        # Nettoyer les noms de colonnes
        df_clean.columns = df_clean.columns.str.strip().str.lower()
        
        # Mapping des colonnes
        column_mapping = {
            'établissement': 'nom',
            'etablissement': 'nom',
            'type d\'établissement': 'type_etablissement',
            'type_etablissement': 'type_etablissement',
            'directeur/directrice': 'directeur',
            'directeur': 'directeur',
            'commune': 'commune',
            'téléphone': 'telephone',
            'telephone': 'telephone',
            'observations': 'observations'
        }
        
        # Renommer les colonnes
        for old_col, new_col in column_mapping.items():
            if old_col in df_clean.columns:
                df_clean = df_clean.rename(columns={old_col: new_col})
        
        # Nettoyer les données
        for col in ['nom', 'directeur', 'commune']:
            if col in df_clean.columns:
                df_clean[col] = df_clean[col].astype(str).str.strip()
                df_clean[col] = df_clean[col].replace(['nan', 'NaN', ''], None)
        
        # Nettoyer les téléphones
        if 'telephone' in df_clean.columns:
            df_clean['telephone'] = df_clean['telephone'].astype(str)
            df_clean['telephone'] = df_clean['telephone'].str.replace(r'[^\d\+\-\s\(\)]', '', regex=True)
            df_clean['telephone'] = df_clean['telephone'].replace(['nan', ''], None)
        
        # Déterminer le statut (public/privé) basé sur le type ou le nom
        if 'statut' not in df_clean.columns:
            df_clean['statut'] = 'public'  # Par défaut
            if 'type_etablissement' in df_clean.columns:
                mask_prive = df_clean['type_etablissement'].str.contains('privé|Privé', na=False)
                df_clean.loc[mask_prive, 'statut'] = 'prive'
        
        logging.info(f"Établissements nettoyés: {len(df_clean)} lignes")
        return df_clean
    
    def nettoyer_donnees_personnel(self, df):
        """Nettoyer et standardiser les données du personnel"""
        df_clean = df.copy()
        
        # Nettoyer les noms de colonnes
        df_clean.columns = df_clean.columns.str.strip().str.lower()
        
        # Mapping des colonnes
        column_mapping = {
            'nom et prénom': 'nom_complet',
            'nom et prenom': 'nom_complet',
            'nom': 'nom',
            'prénom': 'prenom',
            'prenom': 'prenom',
            'sexe': 'genre',
            'genre': 'genre',
            'âge': 'age',
            'age': 'age',
            'fonction': 'fonction',
            'lieu de service': 'lieu_service',
            'lieu_service': 'lieu_service',
            'téléphone': 'telephone',
            'telephone': 'telephone'
        }
        
        # Renommer les colonnes
        for old_col, new_col in column_mapping.items():
            if old_col in df_clean.columns:
                df_clean = df_clean.rename(columns={old_col: new_col})
        
        # Séparer nom et prénom si nom_complet existe
        if 'nom_complet' in df_clean.columns and 'nom' not in df_clean.columns:
            noms_complets = df_clean['nom_complet'].str.split(' ', n=1, expand=True)
            df_clean['nom'] = noms_complets[0] if not noms_complets.empty else ''
            df_clean['prenom'] = noms_complets[1] if len(noms_complets.columns) > 1 else ''
        
        # Nettoyer les données texte
        for col in ['nom', 'prenom', 'fonction', 'lieu_service']:
            if col in df_clean.columns:
                df_clean[col] = df_clean[col].astype(str).str.strip()
                df_clean[col] = df_clean[col].replace(['nan', 'NaN', ''], None)
        
        # Nettoyer le genre
        if 'genre' in df_clean.columns:
            df_clean['genre'] = df_clean['genre'].astype(str).str.upper()
            df_clean['genre'] = df_clean['genre'].map({
                'M': 'M', 'MASCULIN': 'M', 'HOMME': 'M', 'H': 'M',
                'F': 'F', 'FEMININ': 'F', 'FÉMININ': 'F', 'FEMME': 'F'
            })
        
        # Nettoyer l'âge
        if 'age' in df_clean.columns:
            df_clean['age'] = pd.to_numeric(df_clean['age'], errors='coerce')
            df_clean['age'] = df_clean['age'].where((df_clean['age'] >= 18) & (df_clean['age'] <= 70))
        
        # Nettoyer les téléphones
        if 'telephone' in df_clean.columns:
            df_clean['telephone'] = df_clean['telephone'].astype(str)
            df_clean['telephone'] = df_clean['telephone'].str.replace(r'[^\d\+\-\s\(\)]', '', regex=True)
            df_clean['telephone'] = df_clean['telephone'].replace(['nan', ''], None)
        
        logging.info(f"Personnel nettoyé: {len(df_clean)} lignes")
        return df_clean
    
    def migrer_etablissements(self, fichier_excel):
        """Migrer les données des établissements"""
        try:
            # Lire le fichier Excel
            if 'bd.xlsx' in fichier_excel:
                df = pd.read_excel(fichier_excel, sheet_name=0)  # Première feuille
            else:
                df = pd.read_excel(fichier_excel)
            
            logging.info(f"Lecture de {fichier_excel}: {len(df)} lignes")
            
            # Nettoyer les données
            df_clean = self.nettoyer_donnees_etablissement(df)
            
            # Insérer en base
            cursor = self.conn.cursor()
            inserts = 0
            
            for _, row in df_clean.iterrows():
                try:
                    cursor.execute('''
                        INSERT INTO etablissement (
                            nom, type_etablissement, directeur, commune, 
                            telephone, statut, observations
                        ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        row.get('nom'),
                        row.get('type_etablissement'),
                        row.get('directeur'),
                        row.get('commune'),
                        row.get('telephone'),
                        row.get('statut', 'public'),
                        row.get('observations')
                    ))
                    inserts += 1
                except Exception as e:
                    logging.warning(f"Erreur insertion établissement {row.get('nom', 'N/A')}: {e}")
            
            self.conn.commit()
            logging.info(f"Établissements migrés: {inserts}/{len(df_clean)}")
            return inserts
            
        except Exception as e:
            logging.error(f"Erreur migration établissements: {e}")
            return 0
    
    def migrer_personnel(self, fichier_excel):
        """Migrer les données du personnel"""
        try:
            # Lire le fichier Excel
            df = pd.read_excel(fichier_excel)
            logging.info(f"Lecture de {fichier_excel}: {len(df)} lignes")
            
            # Nettoyer les données
            df_clean = self.nettoyer_donnees_personnel(df)
            
            # Insérer en base
            cursor = self.conn.cursor()
            inserts = 0
            
            for _, row in df_clean.iterrows():
                try:
                    cursor.execute('''
                        INSERT INTO personnel (
                            nom, prenom, genre, age, fonction, 
                            lieu_service, telephone
                        ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        row.get('nom'),
                        row.get('prenom'),
                        row.get('genre'),
                        row.get('age'),
                        row.get('fonction'),
                        row.get('lieu_service'),
                        row.get('telephone')
                    ))
                    inserts += 1
                except Exception as e:
                    logging.warning(f"Erreur insertion personnel {row.get('nom', 'N/A')}: {e}")
            
            self.conn.commit()
            logging.info(f"Personnel migré: {inserts}/{len(df_clean)}")
            return inserts
            
        except Exception as e:
            logging.error(f"Erreur migration personnel: {e}")
            return 0
    
    def creer_utilisateur_admin(self):
        """Créer un utilisateur administrateur par défaut"""
        try:
            from werkzeug.security import generate_password_hash
            
            cursor = self.conn.cursor()
            
            # Vérifier si l'admin existe déjà
            cursor.execute("SELECT id FROM users WHERE username = ?", ('admin',))
            if cursor.fetchone():
                logging.info("Utilisateur admin existe déjà")
                return True
            
            # Créer l'admin
            password_hash = generate_password_hash('admin123')
            cursor.execute('''
                INSERT INTO users (
                    username, email, password_hash, prenom, nom, 
                    role, is_active
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                'admin',
                'admin@ief-louga.sn',
                password_hash,
                'Système',
                'Administrateur',
                'admin',
                True
            ))
            
            self.conn.commit()
            logging.info("Utilisateur admin créé avec succès")
            return True
            
        except Exception as e:
            logging.error(f"Erreur création admin: {e}")
            return False
    
    def fermer_connexion(self):
        """Fermer la connexion à la base de données"""
        if self.conn:
            self.conn.close()
            logging.info("Connexion fermée")

def main():
    """Fonction principale de migration"""
    print("🚀 Migration des données IEF Louga")
    print("=" * 50)
    
    # Initialiser le migrateur
    migrateur = MigrateurDonnees()
    
    if not migrateur.connecter_db():
        print("❌ Échec de la connexion à la base de données")
        return
    
    # Créer les tables
    if not migrateur.creer_tables():
        print("❌ Échec de la création des tables")
        return
    
    print("✅ Tables créées avec succès")
    
    # Créer l'utilisateur admin
    if migrateur.creer_utilisateur_admin():
        print("✅ Utilisateur admin créé")
    
    # Chemins des fichiers Excel
    fichiers = [
        'bd.xlsx',
        'personnel enseignant 1.xlsx',
        'personnel enseignant 2.xlsx'
    ]
    
    total_etablissements = 0
    total_personnel = 0
    
    # Migrer les données
    for fichier in fichiers:
        if Path(fichier).exists():
            print(f"\n📂 Traitement de {fichier}...")
            
            if 'bd.xlsx' in fichier:
                # Migration des établissements
                nb = migrateur.migrer_etablissements(fichier)
                total_etablissements += nb
                print(f"   ✅ {nb} établissements migrés")
            
            elif 'personnel' in fichier:
                # Migration du personnel
                nb = migrateur.migrer_personnel(fichier)
                total_personnel += nb
                print(f"   ✅ {nb} personnel migré")
        else:
            print(f"   ⚠️  Fichier {fichier} introuvable")
    
    # Statistiques finales
    print("\n" + "=" * 50)
    print("📊 RÉSUMÉ DE LA MIGRATION")
    print("=" * 50)
    print(f"🏫 Établissements migrés: {total_etablissements}")
    print(f"👥 Personnel migré: {total_personnel}")
    print(f"👤 Utilisateurs créés: 1 (admin)")
    print("\n🔐 Connexion admin:")
    print("   Utilisateur: admin")
    print("   Mot de passe: admin123")
    
    # Fermer la connexion
    migrateur.fermer_connexion()
    
    print("\n✅ Migration terminée avec succès!")
    print("🚀 Vous pouvez maintenant lancer l'application Flask")

if __name__ == "__main__":
    main()
