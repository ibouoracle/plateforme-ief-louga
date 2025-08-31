#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analyse Rapide des Données IEF Louga
Data Analyst International
"""

import os
import sys

try:
    import pandas as pd
    print("✅ Pandas importé avec succès")
except ImportError:
    print("❌ Erreur: Pandas non disponible")
    print("Installation en cours...")
    os.system(f"{sys.executable} -m pip install pandas openpyxl xlrd numpy")
    import pandas as pd

def analyser_fichiers_excel():
    repertoire = r"d:\Formations\S3\Projet tutoriel\Projets"
    
    print("🔍 ANALYSE IEF LOUGA - DONNÉES ÉTABLISSEMENT")
    print("=" * 60)
    
    # Identifier les fichiers Excel
    fichiers_excel = []
    for fichier in os.listdir(repertoire):
        if fichier.endswith(('.xlsx', '.xls')):
            chemin = os.path.join(repertoire, fichier)
            taille = os.path.getsize(chemin)
            fichiers_excel.append({
                'nom': fichier,
                'chemin': chemin,
                'taille_kb': round(taille / 1024, 2)
            })
    
    print(f"📁 Fichiers Excel trouvés: {len(fichiers_excel)}")
    for f in fichiers_excel:
        print(f"  • {f['nom']} ({f['taille_kb']} KB)")
    
    # Analyser chaque fichier
    for fichier_info in fichiers_excel:
        print(f"\n📊 ANALYSE: {fichier_info['nom']}")
        print("-" * 50)
        
        try:
            # Lire le fichier Excel
            excel_file = pd.ExcelFile(fichier_info['chemin'])
            onglets = excel_file.sheet_names
            
            print(f"📋 Onglets ({len(onglets)}): {onglets}")
            
            # Analyser chaque onglet
            for i, onglet in enumerate(onglets):
                print(f"\n  📄 ONGLET {i+1}: '{onglet}'")
                
                try:
                    # Essayer de lire avec différents headers
                    df = None
                    for header in [0, 1, 2, None]:
                        try:
                            df = pd.read_excel(fichier_info['chemin'], sheet_name=onglet, header=header)
                            if not df.empty and df.shape[1] > 1:
                                break
                        except:
                            continue
                    
                    if df is None or df.empty:
                        print("    ⚠️ Onglet vide ou illisible")
                        continue
                    
                    lignes, colonnes = df.shape
                    print(f"    📐 Dimensions: {lignes} lignes × {colonnes} colonnes")
                    print(f"    📊 Colonnes: {list(df.columns)[:5]}...")  # Premiers 5 colonnes
                    
                    # Afficher les premières lignes
                    print(f"    📄 Aperçu des données:")
                    print(df.head(3).to_string(max_cols=5, max_colwidth=15))
                    
                    # Compter les valeurs non vides
                    valeurs_non_vides = df.count().sum()
                    total_cellules = lignes * colonnes
                    print(f"    📈 Données: {valeurs_non_vides}/{total_cellules} cellules remplies")
                    
                except Exception as e:
                    print(f"    ❌ Erreur onglet '{onglet}': {str(e)}")
                    
        except Exception as e:
            print(f"❌ Erreur fichier '{fichier_info['nom']}': {str(e)}")
    
    print(f"\n✅ ANALYSE TERMINÉE")

if __name__ == "__main__":
    analyser_fichiers_excel()
