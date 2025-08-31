#!/usr/bin/env python3
"""
Script pour tester l'importation complète des données via l'API
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'plateforme_ief_louga'))

from app import create_app, db
from app.models import Etablissement, Personnel
from app.routes.admin import import_etablissements_from_excel, import_personnel_from_excel

def test_full_import():
    """Test d'importation complète des données"""
    print("🚀 Test d'importation complète des données Excel")
    print("=" * 60)
    
    # Créer l'application Flask
    app = create_app()
    
    with app.app_context():
        # État initial
        etab_before = Etablissement.query.count()
        personnel_before = Personnel.query.count()
        
        print(f"📊 État initial:")
        print(f"   Établissements: {etab_before}")
        print(f"   Personnel: {personnel_before}")
        
        # Chemins des fichiers
        base_dir = os.path.dirname(__file__)
        files = {
            'etablissements': os.path.join(base_dir, 'bd.xlsx'),
            'personnel1': os.path.join(base_dir, 'personnel enseignant 1.xlsx'),
            'personnel2': os.path.join(base_dir, 'personnel enseignant 2.xlsx')
        }
        
        results = {
            'etablissements_added': 0,
            'personnel_added': 0,
            'errors': []
        }
        
        print(f"\n📥 Importation des établissements...")
        # Importer les établissements
        if os.path.exists(files['etablissements']):
            try:
                count = import_etablissements_from_excel(files['etablissements'])
                results['etablissements_added'] = count
                print(f"   ✅ {count} établissements importés")
            except Exception as e:
                error_msg = f"Erreur établissements: {str(e)}"
                results['errors'].append(error_msg)
                print(f"   ❌ {error_msg}")
        else:
            error_msg = "Fichier bd.xlsx non trouvé"
            results['errors'].append(error_msg)
            print(f"   ❌ {error_msg}")
        
        print(f"\n📥 Importation du personnel...")
        # Importer le personnel
        for key, filename in [('personnel1', 'personnel enseignant 1.xlsx'), ('personnel2', 'personnel enseignant 2.xlsx')]:
            if os.path.exists(files[key]):
                try:
                    count = import_personnel_from_excel(files[key])
                    results['personnel_added'] += count
                    print(f"   ✅ {count} membres du personnel importés depuis {filename}")
                except Exception as e:
                    error_msg = f"Erreur {filename}: {str(e)}"
                    results['errors'].append(error_msg)
                    print(f"   ❌ {error_msg}")
            else:
                error_msg = f"Fichier {filename} non trouvé"
                results['errors'].append(error_msg)
                print(f"   ❌ {error_msg}")
        
        # État final
        etab_after = Etablissement.query.count()
        personnel_after = Personnel.query.count()
        
        print(f"\n📊 État final:")
        print(f"   Établissements: {etab_after} (+{etab_after - etab_before})")
        print(f"   Personnel: {personnel_after} (+{personnel_after - personnel_before})")
        
        print(f"\n📋 Résumé de l'importation:")
        print(f"   ✅ Nouveaux établissements: {results['etablissements_added']}")
        print(f"   ✅ Nouveau personnel: {results['personnel_added']}")
        if results['errors']:
            print(f"   ⚠️ Erreurs rencontrées: {len(results['errors'])}")
            for error in results['errors']:
                print(f"      - {error}")
        
        # Quelques exemples de données importées
        print(f"\n📝 Exemples d'établissements importés:")
        for etab in Etablissement.query.limit(3):
            print(f"   - {etab.nom} ({etab.commune}, {etab.arrondissement})")
        
        if Personnel.query.count() > 0:
            print(f"\n👥 Exemples de personnel importé:")
            for pers in Personnel.query.limit(3):
                print(f"   - {pers.nom} {pers.prenom} ({pers.fonction or 'N/A'})")

if __name__ == "__main__":
    test_full_import()
