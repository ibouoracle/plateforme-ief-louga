#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test rapide pour verifier l'import avec gestion des doublons
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'plateforme_ief_louga'))

from app import create_app
from app.models.etablissement import Etablissement  
from app.models.personnel import Personnel
from app.routes.admin import import_etablissements_from_excel, import_personnel_from_excel

def test_quick_import():
    """Test rapide d'importation avec gestion des doublons"""
    print("Test rapide d'importation")
    print("=" * 50)
    
    try:
        # Creer l'application
        app = create_app()
        
        with app.app_context():
            # Comptage initial
            etab_avant = Etablissement.query.count()
            personnel_avant = Personnel.query.count()
            
            print(f"Avant import:")
            print(f"   Etablissements: {etab_avant}")
            print(f"   Personnel: {personnel_avant}")
            
            # Test import etablissements
            print("\nImport etablissements...")
            count_etab = import_etablissements_from_excel("bd.xlsx")
            print(f"   {count_etab} etablissements importes")
            
            # Test import personnel
            print("\nImport personnel...")
            count_personnel1 = import_personnel_from_excel("personnel enseignant 1.xlsx")
            print(f"   {count_personnel1} membres du personnel importes depuis fichier 1")
            
            count_personnel2 = import_personnel_from_excel("personnel enseignant 2.xlsx")
            print(f"   {count_personnel2} membres du personnel importes depuis fichier 2")
            
            # Comptage final
            etab_apres = Etablissement.query.count()
            personnel_apres = Personnel.query.count()
            
            print(f"\nApres import:")
            print(f"   Etablissements: {etab_apres} (+{etab_apres - etab_avant})")
            print(f"   Personnel: {personnel_apres} (+{personnel_apres - personnel_avant})")
            
            print("\nTest termine avec succes!")
            
    except Exception as e:
        print(f"Erreur: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_quick_import()
