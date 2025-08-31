#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de test pour analyser les fichiers Excel
"""

import pandas as pd
import os

def analyze_excel_files():
    """Analyser la structure des fichiers Excel"""
    print("🔍 Analyse des fichiers Excel...")
    
    data_dir = os.path.dirname(__file__)
    files_to_analyze = [
        'bd.xlsx',
        'personnel enseignant 1.xlsx', 
        'personnel enseignant 2.xlsx'
    ]
    
    for filename in files_to_analyze:
        filepath = os.path.join(data_dir, filename)
        print(f"\n📊 Analyse de {filename}:")
        
        if os.path.exists(filepath):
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
                        print(f"      - Aperçu des 2 premières lignes:")
                        for i in range(min(2, len(df))):
                            print(f"        Ligne {i+1}: {dict(df.iloc[i])}")
                    print()
                    
            except Exception as e:
                print(f"   ❌ Erreur lors de l'analyse: {str(e)}")
        else:
            print(f"   ❌ Fichier non trouvé: {filepath}")

if __name__ == "__main__":
    analyze_excel_files()
