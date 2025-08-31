#!/usr/bin/env python3
"""
Test simple d'importation direct sans interface web
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'plateforme_ief_louga'))

from app import create_app, db
from app.models import Etablissement, Personnel
import pandas as pd

def test_direct_import():
    """Test d'importation directe"""
    print("🚀 Test d'importation directe des données Excel")
    print("=" * 50)
    
    # Créer l'application Flask
    app = create_app()
    
    with app.app_context():
        # Vérifier l'état initial de la base de données
        etab_count_before = Etablissement.query.count()
        personnel_count_before = Personnel.query.count()
        
        print(f"📊 État initial:")
        print(f"   Établissements: {etab_count_before}")
        print(f"   Personnel: {personnel_count_before}")
        
        # Test d'analyse des fichiers Excel
        print("\n🔍 Analyse des fichiers Excel:")
        
        files_to_check = [
            'bd.xlsx',
            'personnel enseignant 1.xlsx',
            'personnel enseignant 2.xlsx'
        ]
        
        for filename in files_to_check:
            filepath = os.path.join(os.path.dirname(__file__), filename)
            if os.path.exists(filepath):
                try:
                    df = pd.read_excel(filepath)
                    print(f"   ✅ {filename}: {df.shape[0]} lignes, {df.shape[1]} colonnes")
                    print(f"      Colonnes: {list(df.columns)[:5]}{'...' if len(df.columns) > 5 else ''}")
                except Exception as e:
                    print(f"   ❌ {filename}: Erreur - {e}")
            else:
                print(f"   ❌ {filename}: Fichier non trouvé")
        
        # Test d'importation simple
        print("\n📥 Test d'importation des établissements:")
        try:
            bd_path = os.path.join(os.path.dirname(__file__), 'bd.xlsx')
            if os.path.exists(bd_path):
                df = pd.read_excel(bd_path)
                
                # Importer quelques établissements de test (les 5 premiers)
                for i, row in df.head(5).iterrows():
                    etablissement = Etablissement(
                        nom=str(row.get('ETABLISSEMENT', '')),
                        type_etablissement=str(row.get('CYCLE', 'ELEMENTAIRE')),  # Utiliser CYCLE comme type
                        commune=str(row.get('COMMUNE', '')),
                        arrondissement=str(row.get('ARRONDISSEMENT', '')),
                        district=str(row.get('DISTRICT', '')),
                        zone=str(row.get('ZONE', '')),
                        adresse=str(row.get('ADRESSE', '')),
                        statut=str(row.get('STATUT', '')),
                        type_statut=str(row.get('TYPE STATUT', '')),
                        cycle=str(row.get('CYCLE', '')),
                        directeur=str(row.get('DIRECTEUR', '')),
                        contact_1=str(row.get('CONTACT_1', '')),
                        contact_2=str(row.get('CONTACT_2', '')),
                        email_directeur=str(row.get('Email_DIRECTEUR', ''))
                    )
                    
                    # Vérifier si l'établissement existe déjà
                    existing = Etablissement.query.filter_by(nom=etablissement.nom).first()
                    if not existing:
                        db.session.add(etablissement)
                
                db.session.commit()
                print("   ✅ Établissements importés avec succès")
            else:
                print("   ❌ Fichier bd.xlsx non trouvé")
        except Exception as e:
            print(f"   ❌ Erreur lors de l'importation: {e}")
        
        # Vérifier l'état final
        etab_count_after = Etablissement.query.count()
        personnel_count_after = Personnel.query.count()
        
        print(f"\n📊 État final:")
        print(f"   Établissements: {etab_count_after} (+{etab_count_after - etab_count_before})")
        print(f"   Personnel: {personnel_count_after} (+{personnel_count_after - personnel_count_before})")

if __name__ == "__main__":
    test_direct_import()
