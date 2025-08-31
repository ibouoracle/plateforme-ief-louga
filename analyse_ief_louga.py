#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analyse Exhaustive des Données IEF Louga
Analyste: Data Analyst International
Date: 30 Août 2025
"""

import pandas as pd
import numpy as np
import os
import warnings
from datetime import datetime
import json
import sys

warnings.filterwarnings('ignore')

class AnalyseIEFLouga:
    def __init__(self, repertoire_projet):
        self.repertoire = repertoire_projet
        self.fichiers_excel = []
        self.resultats_analyse = {}
        self.rapport_complet = {}
        
    def identifier_fichiers_excel(self):
        """Identifier tous les fichiers Excel dans le répertoire"""
        print("🔍 IDENTIFICATION DES FICHIERS EXCEL")
        print("=" * 50)
        
        for fichier in os.listdir(self.repertoire):
            if fichier.endswith(('.xlsx', '.xls')):
                chemin_complet = os.path.join(self.repertoire, fichier)
                taille = os.path.getsize(chemin_complet)
                self.fichiers_excel.append({
                    'nom': fichier,
                    'chemin': chemin_complet,
                    'taille': taille,
                    'taille_mb': round(taille / (1024 * 1024), 2)
                })
                print(f"📁 {fichier} - Taille: {round(taille / (1024 * 1024), 2)} MB")
        
        print(f"\n✅ Total: {len(self.fichiers_excel)} fichiers Excel identifiés")
        return self.fichiers_excel
    
    def analyser_structure_fichier(self, chemin_fichier, nom_fichier):
        """Analyse exhaustive de la structure d'un fichier Excel"""
        print(f"\n🔬 ANALYSE DÉTAILLÉE: {nom_fichier}")
        print("=" * 60)
        
        try:
            # Lire tous les onglets du fichier
            excel_file = pd.ExcelFile(chemin_fichier)
            onglets = excel_file.sheet_names
            
            print(f"📊 Nombre d'onglets: {len(onglets)}")
            print(f"📋 Liste des onglets: {onglets}")
            
            analyse_fichier = {
                'nom_fichier': nom_fichier,
                'nombre_onglets': len(onglets),
                'liste_onglets': onglets,
                'analyse_par_onglet': {}
            }
            
            # Analyser chaque onglet
            for i, onglet in enumerate(onglets):
                print(f"\n📄 ONGLET {i+1}: '{onglet}'")
                print("-" * 40)
                
                try:
                    # Lire l'onglet
                    df = pd.read_excel(chemin_fichier, sheet_name=onglet, header=None)
                    
                    # Informations de base
                    nb_lignes, nb_colonnes = df.shape
                    print(f"  📐 Dimensions: {nb_lignes} lignes × {nb_colonnes} colonnes")
                    
                    # Analyser les en-têtes potentiels
                    entetes_potentiels = []
                    for row_idx in range(min(5, nb_lignes)):  # Vérifier les 5 premières lignes
                        row_data = df.iloc[row_idx].dropna().tolist()
                        if row_data:
                            entetes_potentiels.append({
                                'ligne': row_idx,
                                'contenu': row_data[:10]  # Premiers 10 éléments
                            })
                    
                    print(f"  📝 En-têtes potentiels détectés:")
                    for entete in entetes_potentiels:
                        print(f"    Ligne {entete['ligne']}: {entete['contenu']}")
                    
                    # Statistiques des données
                    cellules_vides = df.isnull().sum().sum()
                    cellules_totales = nb_lignes * nb_colonnes
                    pourcentage_vide = (cellules_vides / cellules_totales * 100) if cellules_totales > 0 else 0
                    
                    print(f"  📊 Cellules vides: {cellules_vides}/{cellules_totales} ({pourcentage_vide:.1f}%)")
                    
                    # Analyse du contenu par colonne
                    analyse_colonnes = {}
                    for col_idx in range(nb_colonnes):
                        colonne = df.iloc[:, col_idx]
                        valeurs_uniques = colonne.dropna().nunique()
                        type_predominant = self.detecter_type_colonne(colonne)
                        
                        analyse_colonnes[f'Colonne_{col_idx}'] = {
                            'valeurs_uniques': valeurs_uniques,
                            'type_predominant': type_predominant,
                            'echantillon': colonne.dropna().head(5).tolist() if not colonne.dropna().empty else []
                        }
                    
                    print(f"  🔍 Analyse des colonnes:")
                    for col_name, col_info in list(analyse_colonnes.items())[:5]:  # Afficher les 5 premières
                        print(f"    {col_name}: {col_info['valeurs_uniques']} valeurs uniques, Type: {col_info['type_predominant']}")
                    
                    # Sauvegarder l'analyse de l'onglet
                    analyse_fichier['analyse_par_onglet'][onglet] = {
                        'dimensions': {'lignes': nb_lignes, 'colonnes': nb_colonnes},
                        'entetes_potentiels': entetes_potentiels,
                        'statistiques': {
                            'cellules_vides': cellules_vides,
                            'cellules_totales': cellules_totales,
                            'pourcentage_vide': pourcentage_vide
                        },
                        'analyse_colonnes': analyse_colonnes,
                        'echantillon_donnees': df.head(3).to_dict() if not df.empty else {}
                    }
                    
                except Exception as e:
                    print(f"  ❌ Erreur lors de l'analyse de l'onglet '{onglet}': {str(e)}")
                    analyse_fichier['analyse_par_onglet'][onglet] = {'erreur': str(e)}
            
            return analyse_fichier
            
        except Exception as e:
            print(f"❌ Erreur lors de l'analyse du fichier {nom_fichier}: {str(e)}")
            return {'nom_fichier': nom_fichier, 'erreur': str(e)}
    
    def detecter_type_colonne(self, colonne):
        """Détecter le type prédominant d'une colonne"""
        colonne_clean = colonne.dropna()
        if colonne_clean.empty:
            return 'vide'
        
        # Vérifier les types
        is_numeric = pd.to_numeric(colonne_clean, errors='coerce').notna().sum()
        is_date = pd.to_datetime(colonne_clean, errors='coerce').notna().sum()
        is_text = len(colonne_clean)
        
        if is_numeric / len(colonne_clean) > 0.8:
            return 'numérique'
        elif is_date / len(colonne_clean) > 0.8:
            return 'date'
        else:
            return 'texte'
    
    def analyser_contenu_detaille(self, chemin_fichier, nom_fichier):
        """Analyse détaillée du contenu des données"""
        print(f"\n🎯 ANALYSE DÉTAILLÉE DU CONTENU: {nom_fichier}")
        print("=" * 60)
        
        try:
            excel_file = pd.ExcelFile(chemin_fichier)
            analyse_contenu = {}
            
            for onglet in excel_file.sheet_names:
                print(f"\n📋 Contenu de l'onglet: '{onglet}'")
                print("-" * 40)
                
                # Essayer différentes approches de lecture
                for header_row in [0, 1, 2, None]:
                    try:
                        df = pd.read_excel(chemin_fichier, sheet_name=onglet, header=header_row)
                        if not df.empty and df.shape[1] > 1:
                            break
                    except:
                        continue
                
                if df.empty:
                    print("  ⚠️ Onglet vide ou illisible")
                    continue
                
                print(f"  📐 Dimensions finales: {df.shape}")
                print(f"  📊 Colonnes: {list(df.columns)}")
                
                # Afficher un échantillon des données
                print(f"\n  📄 Échantillon des données (5 premières lignes):")
                print(df.head().to_string(max_cols=10, max_colwidth=20))
                
                # Statistiques descriptives pour les colonnes numériques
                colonnes_numeriques = df.select_dtypes(include=[np.number]).columns
                if len(colonnes_numeriques) > 0:
                    print(f"\n  📈 Statistiques des colonnes numériques:")
                    print(df[colonnes_numeriques].describe())
                
                # Analyse des valeurs manquantes
                valeurs_manquantes = df.isnull().sum()
                if valeurs_manquantes.sum() > 0:
                    print(f"\n  ❌ Valeurs manquantes par colonne:")
                    for col, missing in valeurs_manquantes.items():
                        if missing > 0:
                            print(f"    {col}: {missing} ({missing/len(df)*100:.1f}%)")
                
                # Sauvegarder l'analyse
                analyse_contenu[onglet] = {
                    'dataframe_info': df.info(),
                    'colonnes': list(df.columns),
                    'types_donnees': df.dtypes.to_dict(),
                    'valeurs_manquantes': valeurs_manquantes.to_dict(),
                    'statistiques_descriptives': df.describe().to_dict() if not df.select_dtypes(include=[np.number]).empty else {},
                    'echantillon': df.head(10).to_dict()
                }
            
            return analyse_contenu
            
        except Exception as e:
            print(f"❌ Erreur lors de l'analyse détaillée: {str(e)}")
            return {'erreur': str(e)}
    
    def generer_rapport_complet(self):
        """Générer un rapport complet de l'analyse"""
        print(f"\n📊 GÉNÉRATION DU RAPPORT COMPLET")
        print("=" * 50)
        
        rapport = {
            'metadata': {
                'date_analyse': datetime.now().isoformat(),
                'analyste': 'Data Analyst International',
                'repertoire_analyse': self.repertoire,
                'nombre_fichiers': len(self.fichiers_excel)
            },
            'fichiers_analyses': self.resultats_analyse,
            'resume_executif': self.generer_resume_executif()
        }
        
        # Sauvegarder le rapport en JSON
        with open(os.path.join(self.repertoire, 'rapport_analyse_ief_louga.json'), 'w', encoding='utf-8') as f:
            json.dump(rapport, f, ensure_ascii=False, indent=2, default=str)
        
        print("✅ Rapport JSON sauvegardé: rapport_analyse_ief_louga.json")
        
        # Générer un rapport texte lisible
        self.generer_rapport_texte(rapport)
        
        return rapport
    
    def generer_resume_executif(self):
        """Générer un résumé exécutif de l'analyse"""
        total_onglets = 0
        total_lignes = 0
        total_colonnes = 0
        
        for fichier, analyse in self.resultats_analyse.items():
            if 'analyse_par_onglet' in analyse:
                total_onglets += len(analyse['analyse_par_onglet'])
                for onglet, details in analyse['analyse_par_onglet'].items():
                    if 'dimensions' in details:
                        total_lignes += details['dimensions']['lignes']
                        total_colonnes += details['dimensions']['colonnes']
        
        return {
            'total_fichiers': len(self.fichiers_excel),
            'total_onglets': total_onglets,
            'total_lignes_donnees': total_lignes,
            'total_colonnes': total_colonnes,
            'taille_totale_mb': sum([f['taille_mb'] for f in self.fichiers_excel])
        }
    
    def generer_rapport_texte(self, rapport):
        """Générer un rapport texte lisible"""
        nom_rapport = os.path.join(self.repertoire, 'RAPPORT_ANALYSE_IEF_LOUGA.txt')
        
        with open(nom_rapport, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("RAPPORT D'ANALYSE EXHAUSTIVE - IEF LOUGA\n")
            f.write("Data Analyst International\n")
            f.write(f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write("=" * 80 + "\n\n")
            
            # Résumé exécutif
            resume = rapport['resume_executif']
            f.write("RÉSUMÉ EXÉCUTIF\n")
            f.write("-" * 20 + "\n")
            f.write(f"• Nombre de fichiers analysés: {resume['total_fichiers']}\n")
            f.write(f"• Nombre total d'onglets: {resume['total_onglets']}\n")
            f.write(f"• Nombre total de lignes: {resume['total_lignes_donnees']:,}\n")
            f.write(f"• Nombre total de colonnes: {resume['total_colonnes']}\n")
            f.write(f"• Taille totale des données: {resume['taille_totale_mb']:.2f} MB\n\n")
            
            # Détails par fichier
            for nom_fichier, analyse in rapport['fichiers_analyses'].items():
                f.write(f"FICHIER: {nom_fichier}\n")
                f.write("=" * 50 + "\n")
                
                if 'erreur' in analyse:
                    f.write(f"ERREUR: {analyse['erreur']}\n\n")
                    continue
                
                f.write(f"Nombre d'onglets: {analyse['nombre_onglets']}\n")
                f.write(f"Liste des onglets: {', '.join(analyse['liste_onglets'])}\n\n")
                
                for onglet, details in analyse['analyse_par_onglet'].items():
                    f.write(f"  ONGLET: {onglet}\n")
                    f.write(f"  {'-' * (len(onglet) + 10)}\n")
                    
                    if 'erreur' in details:
                        f.write(f"  Erreur: {details['erreur']}\n\n")
                        continue
                    
                    dims = details['dimensions']
                    f.write(f"  Dimensions: {dims['lignes']} lignes × {dims['colonnes']} colonnes\n")
                    
                    stats = details['statistiques']
                    f.write(f"  Cellules vides: {stats['cellules_vides']} ({stats['pourcentage_vide']:.1f}%)\n")
                    f.write(f"  Nombre de colonnes analysées: {len(details['analyse_colonnes'])}\n\n")
        
        print(f"✅ Rapport texte sauvegardé: {nom_rapport}")
    
    def executer_analyse_complete(self):
        """Exécuter l'analyse complète de tous les fichiers"""
        print("🚀 DÉBUT DE L'ANALYSE EXHAUSTIVE IEF LOUGA")
        print("=" * 60)
        print(f"📅 Date: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"📂 Répertoire: {self.repertoire}")
        print("=" * 60)
        
        # Étape 1: Identifier les fichiers
        self.identifier_fichiers_excel()
        
        # Étape 2: Analyser chaque fichier
        for fichier_info in self.fichiers_excel:
            nom = fichier_info['nom']
            chemin = fichier_info['chemin']
            
            # Analyse de structure
            analyse_structure = self.analyser_structure_fichier(chemin, nom)
            
            # Analyse de contenu
            analyse_contenu = self.analyser_contenu_detaille(chemin, nom)
            
            # Combiner les analyses
            self.resultats_analyse[nom] = {
                **analyse_structure,
                'analyse_contenu_detaille': analyse_contenu
            }
        
        # Étape 3: Générer le rapport final
        rapport_final = self.generer_rapport_complet()
        
        print(f"\n✅ ANALYSE TERMINÉE AVEC SUCCÈS!")
        print(f"📊 {len(self.fichiers_excel)} fichiers analysés")
        print(f"📄 Rapports générés dans: {self.repertoire}")
        
        return rapport_final

def main():
    # Définir le répertoire du projet
    repertoire_projet = r"d:\Formations\S3\Projet tutoriel\Projets"
    
    # Créer l'instance d'analyse
    analyseur = AnalyseIEFLouga(repertoire_projet)
    
    # Exécuter l'analyse complète
    try:
        rapport = analyseur.executer_analyse_complete()
        print("\n🎉 MISSION ACCOMPLIE!")
        return rapport
    except Exception as e:
        print(f"\n❌ ERREUR CRITIQUE: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    rapport = main()
