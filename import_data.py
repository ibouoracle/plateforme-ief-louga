#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'importation des données Excel - Plateforme IEF Louga
Data Analyst International
Chargement des données depuis bd.xlsx, personnel enseignant 1.xlsx, personnel enseignant 2.xlsx
"""

import pandas as pd
import os
import sys
from datetime import datetime

# Ajouter le chemin de l'application Flask
sys.path.append(os.path.join(os.path.dirname(__file__), 'plateforme_ief_louga'))

from app import create_app, db
from app.models.etablissement import Etablissement
from app.models.personnel import Personnel
from app.models.user import User

class DataImporter:
    """Classe pour importer les données depuis les fichiers Excel"""
    
    def __init__(self):
        self.app = create_app()
        self.data_dir = os.path.dirname(__file__)
        self.errors = []
        self.success_count = {'etablissements': 0, 'personnel': 0}
        
    def analyze_excel_files(self):
        """Analyser la structure des fichiers Excel"""
        print("🔍 Analyse des fichiers Excel...")
        
        files_to_analyze = [
            'bd.xlsx',
            'personnel enseignant 1.xlsx', 
            'personnel enseignant 2.xlsx'
        ]
        
        for filename in files_to_analyze:
            filepath = os.path.join(self.data_dir, filename)
            if os.path.exists(filepath):
                print(f"\n📊 Analyse de {filename}:")
                try:
                    # Lire le fichier Excel et afficher les feuilles
                    excel_file = pd.ExcelFile(filepath)
                    print(f"   Feuilles disponibles: {excel_file.sheet_names}")
                    
                    for sheet_name in excel_file.sheet_names:
                        df = pd.read_excel(filepath, sheet_name=sheet_name)
                        print(f"   📋 Feuille '{sheet_name}':")
                        print(f"      - Dimensions: {df.shape}")
                        print(f"      - Colonnes: {list(df.columns)}")
                        
                        # Afficher les premières lignes pour comprendre la structure
                        if not df.empty:
                            print(f"      - Aperçu des données:")
                            print(df.head(2).to_string(index=False))
                        print()
                        
                except Exception as e:
                    print(f"   ❌ Erreur lors de l'analyse: {str(e)}")
            else:
                print(f"❌ Fichier non trouvé: {filename}")
    
    def load_etablissements_data(self):
        """Charger les données des établissements depuis bd.xlsx"""
        print("\n🏫 Chargement des données des établissements...")
        
        filepath = os.path.join(self.data_dir, 'bd.xlsx')
        if not os.path.exists(filepath):
            print(f"❌ Fichier non trouvé: {filepath}")
            return False
            
        try:
            # Essayer de lire différentes feuilles possibles
            excel_file = pd.ExcelFile(filepath)
            
            # Chercher une feuille qui contient des données d'établissements
            df = None
            for sheet_name in excel_file.sheet_names:
                temp_df = pd.read_excel(filepath, sheet_name=sheet_name)
                if not temp_df.empty:
                    # Vérifier si c'est une feuille d'établissements
                    columns = [col.lower() for col in temp_df.columns]
                    if any(keyword in ' '.join(columns) for keyword in ['etablissement', 'ecole', 'nom', 'type']):
                        df = temp_df
                        print(f"   📋 Utilisation de la feuille: {sheet_name}")
                        break
            
            if df is None:
                # Utiliser la première feuille par défaut
                df = pd.read_excel(filepath, sheet_name=excel_file.sheet_names[0])
                print(f"   📋 Utilisation de la feuille par défaut: {excel_file.sheet_names[0]}")
            
            print(f"   📊 Données trouvées: {len(df)} lignes")
            
            # Mapper les colonnes (adaptation selon la structure réelle)
            column_mapping = self._map_etablissement_columns(df.columns)
            print(f"   🔗 Mapping des colonnes: {column_mapping}")
            
            # Importer les données
            with self.app.app_context():
                for index, row in df.iterrows():
                    try:
                        self._create_etablissement(row, column_mapping)
                        self.success_count['etablissements'] += 1
                    except Exception as e:
                        self.errors.append(f"Ligne {index + 2}: {str(e)}")
                
                db.session.commit()
                
            print(f"   ✅ {self.success_count['etablissements']} établissements importés avec succès")
            return True
            
        except Exception as e:
            print(f"   ❌ Erreur générale: {str(e)}")
            return False
    
    def _map_etablissement_columns(self, columns):
        """Mapper les colonnes du fichier Excel aux champs du modèle Etablissement"""
        column_mapping = {}
        columns_lower = [str(col).lower() for col in columns]
        
        # Mapping basé sur des mots-clés
        mappings = {
            'nom': ['nom', 'etablissement', 'ecole', 'denomination'],
            'type_etablissement': ['type', 'statut', 'categorie'],
            'commune': ['commune', 'localite', 'village'],
            'arrondissement': ['arrondissement', 'dept', 'departement'],
            'adresse': ['adresse', 'localisation', 'lieu'],
            'telephone': ['telephone', 'tel', 'contact', 'numero'],
            'email': ['email', 'mail', 'courriel'],
            'directeur': ['directeur', 'responsable', 'chef'],
            'latitude': ['latitude', 'lat'],
            'longitude': ['longitude', 'lng', 'long']
        }
        
        for field, keywords in mappings.items():
            for i, col in enumerate(columns_lower):
                if any(keyword in col for keyword in keywords):
                    column_mapping[field] = columns[i]
                    break
                    
        return column_mapping
    
    def _create_etablissement(self, row, column_mapping):
        """Créer un établissement depuis une ligne de données"""
        # Vérifier si l'établissement existe déjà
        nom = self._get_value(row, column_mapping.get('nom'))
        if not nom:
            raise ValueError("Nom d'établissement manquant")
            
        existing = Etablissement.query.filter_by(nom=nom).first()
        if existing:
            print(f"   ⚠️  Établissement '{nom}' existe déjà, ignoré")
            return
        
        # Créer le nouvel établissement
        etablissement = Etablissement(
            nom=nom,
            type_etablissement=self._get_value(row, column_mapping.get('type_etablissement')) or 'Public',
            commune=self._get_value(row, column_mapping.get('commune')),
            arrondissement=self._get_value(row, column_mapping.get('arrondissement')),
            adresse=self._get_value(row, column_mapping.get('adresse')),
            telephone=self._get_value(row, column_mapping.get('telephone')),
            email=self._get_value(row, column_mapping.get('email')),
            directeur=self._get_value(row, column_mapping.get('directeur')),
            latitude=self._get_float_value(row, column_mapping.get('latitude')),
            longitude=self._get_float_value(row, column_mapping.get('longitude')),
            date_creation=datetime.now()
        )
        
        db.session.add(etablissement)
        print(f"   ➕ Ajout: {nom}")
    
    def load_personnel_data(self):
        """Charger les données du personnel depuis les fichiers Excel"""
        print("\n👥 Chargement des données du personnel...")
        
        files = [
            'personnel enseignant 1.xlsx',
            'personnel enseignant 2.xlsx'
        ]
        
        for filename in files:
            filepath = os.path.join(self.data_dir, filename)
            if not os.path.exists(filepath):
                print(f"❌ Fichier non trouvé: {filename}")
                continue
                
            print(f"\n📄 Traitement de {filename}...")
            
            try:
                # Lire le fichier
                excel_file = pd.ExcelFile(filepath)
                
                # Utiliser la première feuille ou chercher une feuille appropriée
                df = None
                for sheet_name in excel_file.sheet_names:
                    temp_df = pd.read_excel(filepath, sheet_name=sheet_name)
                    if not temp_df.empty:
                        df = temp_df
                        print(f"   📋 Utilisation de la feuille: {sheet_name}")
                        break
                
                if df is None or df.empty:
                    print(f"   ⚠️  Aucune donnée trouvée dans {filename}")
                    continue
                
                print(f"   📊 Données trouvées: {len(df)} lignes")
                
                # Mapper les colonnes
                column_mapping = self._map_personnel_columns(df.columns)
                print(f"   🔗 Mapping des colonnes: {column_mapping}")
                
                # Importer les données
                with self.app.app_context():
                    for index, row in df.iterrows():
                        try:
                            self._create_personnel(row, column_mapping)
                            self.success_count['personnel'] += 1
                        except Exception as e:
                            self.errors.append(f"{filename} - Ligne {index + 2}: {str(e)}")
                    
                    db.session.commit()
                    
            except Exception as e:
                print(f"   ❌ Erreur lors du traitement: {str(e)}")
        
        print(f"\n   ✅ {self.success_count['personnel']} membres du personnel importés au total")
    
    def _map_personnel_columns(self, columns):
        """Mapper les colonnes du fichier Excel aux champs du modèle Personnel"""
        column_mapping = {}
        columns_lower = [str(col).lower() for col in columns]
        
        mappings = {
            'nom': ['nom', 'family_name', 'surname'],
            'prenom': ['prenom', 'first_name', 'given_name'],
            'genre': ['genre', 'sexe', 'gender', 'sex'],
            'fonction': ['fonction', 'poste', 'job', 'role'],
            'specialite': ['specialite', 'matiere', 'discipline', 'subject'],
            'telephone': ['telephone', 'tel', 'contact', 'numero'],
            'email': ['email', 'mail', 'courriel'],
            'etablissement_nom': ['etablissement', 'ecole', 'school']
        }
        
        for field, keywords in mappings.items():
            for i, col in enumerate(columns_lower):
                if any(keyword in col for keyword in keywords):
                    column_mapping[field] = columns[i]
                    break
                    
        return column_mapping
    
    def _create_personnel(self, row, column_mapping):
        """Créer un membre du personnel depuis une ligne de données"""
        nom = self._get_value(row, column_mapping.get('nom'))
        prenom = self._get_value(row, column_mapping.get('prenom'))
        
        if not nom:
            raise ValueError("Nom manquant")
        
        # Vérifier si la personne existe déjà
        existing = Personnel.query.filter_by(
            nom=nom, 
            prenom=prenom or ''
        ).first()
        if existing:
            print(f"   ⚠️  Personnel '{nom} {prenom or ''}' existe déjà, ignoré")
            return
        
        # Trouver l'établissement
        etablissement = None
        etablissement_nom = self._get_value(row, column_mapping.get('etablissement_nom'))
        if etablissement_nom:
            etablissement = Etablissement.query.filter_by(nom=etablissement_nom).first()
            if not etablissement:
                # Chercher par correspondance partielle
                etablissement = Etablissement.query.filter(
                    Etablissement.nom.ilike(f"%{etablissement_nom}%")
                ).first()
        
        # Créer le nouveau personnel
        personnel = Personnel(
            nom=nom,
            prenom=prenom,
            genre=self._get_value(row, column_mapping.get('genre')) or 'Non spécifié',
            fonction=self._get_value(row, column_mapping.get('fonction')) or 'Enseignant',
            specialite=self._get_value(row, column_mapping.get('specialite')),
            telephone=self._get_value(row, column_mapping.get('telephone')),
            email=self._get_value(row, column_mapping.get('email')),
            etablissement_id=etablissement.id if etablissement else None,
            date_embauche=datetime.now()
        )
        
        db.session.add(personnel)
        print(f"   ➕ Ajout: {nom} {prenom or ''} ({etablissement.nom if etablissement else 'Sans établissement'})")
    
    def _get_value(self, row, column):
        """Récupérer une valeur de la ligne en gérant les valeurs nulles"""
        if column is None or column not in row.index:
            return None
        
        value = row[column]
        if pd.isna(value) or value == '' or str(value).strip() == '':
            return None
        
        return str(value).strip()
    
    def _get_float_value(self, row, column):
        """Récupérer une valeur float de la ligne"""
        if column is None or column not in row.index:
            return None
        
        value = row[column]
        if pd.isna(value):
            return None
        
        try:
            return float(value)
        except (ValueError, TypeError):
            return None
    
    def run_import(self):
        """Exécuter l'importation complète"""
        print("🚀 Démarrage de l'importation des données Excel")
        print("=" * 50)
        
        with self.app.app_context():
            # Analyser les fichiers d'abord
            self.analyze_excel_files()
            
            # Charger les établissements
            self.load_etablissements_data()
            
            # Charger le personnel
            self.load_personnel_data()
            
            # Afficher le résumé
            self.print_summary()
    
    def print_summary(self):
        """Afficher le résumé de l'importation"""
        print("\n" + "=" * 50)
        print("📊 RÉSUMÉ DE L'IMPORTATION")
        print("=" * 50)
        print(f"✅ Établissements importés: {self.success_count['etablissements']}")
        print(f"✅ Personnel importé: {self.success_count['personnel']}")
        
        if self.errors:
            print(f"\n❌ Erreurs rencontrées: {len(self.errors)}")
            for error in self.errors[:10]:  # Afficher les 10 premières erreurs
                print(f"   - {error}")
            if len(self.errors) > 10:
                print(f"   ... et {len(self.errors) - 10} autres erreurs")
        else:
            print("\n🎉 Aucune erreur rencontrée !")

def main():
    """Fonction principale"""
    importer = DataImporter()
    importer.run_import()

if __name__ == "__main__":
    main()
