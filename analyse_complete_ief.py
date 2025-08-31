#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANALYSE EXHAUSTIVE IEF LOUGA - DATA ANALYST INTERNATIONAL
Rapport Professionnel sur les Données Éducatives
Date: 30 Août 2025
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime
import json

class AnalysteIEFLouga:
    def __init__(self):
        self.repertoire = r"d:\Formations\S3\Projet tutoriel\Projets"
        self.donnees = {}
        self.statistiques = {}
        
    def analyser_bd_etablissements(self):
        """Analyse approfondie de la base de données des établissements"""
        print("\n🏫 ANALYSE DÉTAILLÉE - BASE DE DONNÉES ÉTABLISSEMENTS")
        print("=" * 70)
        
        fichier = os.path.join(self.repertoire, "bd.xlsx")
        excel_file = pd.ExcelFile(fichier)
        
        self.donnees['etablissements'] = {}
        
        for onglet in excel_file.sheet_names:
            print(f"\n📋 ANALYSE ONGLET: {onglet}")
            print("-" * 50)
            
            # Lire les données
            df = pd.read_excel(fichier, sheet_name=onglet)
            self.donnees['etablissements'][onglet] = df
            
            # Statistiques de base
            print(f"📊 Total établissements: {len(df)}")
            print(f"📊 Colonnes disponibles: {len(df.columns)}")
            print(f"📋 Liste des colonnes: {list(df.columns)}")
            
            # Analyse par colonne importante
            if 'ARRONDISSEMENT' in df.columns:
                arr_stats = df['ARRONDISSEMENT'].value_counts()
                print(f"\n🏛️ RÉPARTITION PAR ARRONDISSEMENT:")
                for arr, count in arr_stats.head(10).items():
                    print(f"  • {arr}: {count} établissements")
            
            if 'COMMUNE' in df.columns:
                com_stats = df['COMMUNE'].value_counts()
                print(f"\n🏘️ RÉPARTITION PAR COMMUNE (Top 5):")
                for com, count in com_stats.head(5).items():
                    print(f"  • {com}: {count} établissements")
            
            # Analyse des contacts
            if 'CONTACT_1' in df.columns:
                contacts_non_vides = df['CONTACT_1'].notna().sum()
                print(f"\n📞 CONTACTS DISPONIBLES:")
                print(f"  • Contact 1: {contacts_non_vides}/{len(df)} ({contacts_non_vides/len(df)*100:.1f}%)")
                
            if 'Email_DIRECTEUR' in df.columns:
                emails_non_vides = df['Email_DIRECTEUR'].notna().sum()
                print(f"  • Emails directeurs: {emails_non_vides}/{len(df)} ({emails_non_vides/len(df)*100:.1f}%)")
            
            # Sauvegarder les statistiques
            self.statistiques[f'etablissements_{onglet}'] = {
                'total': len(df),
                'colonnes': len(df.columns),
                'arrondissements': df['ARRONDISSEMENT'].nunique() if 'ARRONDISSEMENT' in df.columns else 0,
                'communes': df['COMMUNE'].nunique() if 'COMMUNE' in df.columns else 0,
                'taux_contact': contacts_non_vides/len(df)*100 if 'CONTACT_1' in df.columns else 0,
                'taux_email': emails_non_vides/len(df)*100 if 'Email_DIRECTEUR' in df.columns else 0
            }
    
    def analyser_personnel_enseignant_1(self):
        """Analyse du fichier personnel enseignant 1"""
        print("\n👨‍🏫 ANALYSE DÉTAILLÉE - PERSONNEL ENSEIGNANT 1")
        print("=" * 70)
        
        fichier = os.path.join(self.repertoire, "personnel enseignant 1.xlsx")
        df = pd.read_excel(fichier, sheet_name='Feuil1')
        
        self.donnees['personnel_1'] = df
        
        print(f"📊 Total enseignants: {len(df)}")
        print(f"📊 Colonnes disponibles: {len(df.columns)}")
        print(f"📋 Colonnes: {list(df.columns)}")
        
        # Analyse par sexe
        if 'SEXE' in df.columns:
            sexe_stats = df['SEXE'].value_counts()
            print(f"\n👥 RÉPARTITION PAR SEXE:")
            for sexe, count in sexe_stats.items():
                pourcentage = count/len(df)*100
                print(f"  • {sexe}: {count} ({pourcentage:.1f}%)")
        
        # Analyse des âges (si date de naissance disponible)
        if 'DATE NIAISS' in df.columns:
            try:
                df['DATE_NAISSANCE'] = pd.to_datetime(df['DATE NIAISS'], errors='coerce')
                df['AGE'] = (datetime.now() - df['DATE_NAISSANCE']).dt.days / 365.25
                ages_valides = df['AGE'].dropna()
                
                print(f"\n📅 ANALYSE DES ÂGES:")
                print(f"  • Âge moyen: {ages_valides.mean():.1f} ans")
                print(f"  • Âge médian: {ages_valides.median():.1f} ans")
                print(f"  • Âge minimum: {ages_valides.min():.1f} ans")
                print(f"  • Âge maximum: {ages_valides.max():.1f} ans")
                
                # Tranches d'âge
                tranches = pd.cut(ages_valides, bins=[0, 30, 40, 50, 60, 100], 
                                labels=['<30', '30-40', '40-50', '50-60', '>60'])
                tranche_stats = tranches.value_counts()
                print(f"\n👥 RÉPARTITION PAR TRANCHE D'ÂGE:")
                for tranche, count in tranche_stats.items():
                    print(f"  • {tranche} ans: {count} enseignants")
                    
            except Exception as e:
                print(f"  ⚠️ Erreur analyse âges: {e}")
        
        # Analyse situation familiale
        if 'SITUATION FAMILIALE' in df.columns:
            sit_fam = df['SITUATION FAMILIALE'].value_counts()
            print(f"\n👨‍👩‍👧‍👦 SITUATION FAMILIALE:")
            for sit, count in sit_fam.items():
                print(f"  • {sit}: {count} enseignants")
        
        # Analyse nombre d'enfants
        if 'NBRE D\'ENFANTS' in df.columns:
            try:
                enfants = pd.to_numeric(df['NBRE D\'ENFANTS'], errors='coerce').dropna()
                if not enfants.empty:
                    print(f"\n👶 NOMBRE D'ENFANTS:")
                    print(f"  • Moyenne: {enfants.mean():.1f} enfants")
                    print(f"  • Médiane: {enfants.median():.1f} enfants")
                    print(f"  • Maximum: {enfants.max():.0f} enfants")
                else:
                    print(f"\n👶 NOMBRE D'ENFANTS: Données non exploitables")
            except Exception as e:
                print(f"\n👶 NOMBRE D'ENFANTS: Erreur d'analyse - {e}")
        
        # Sauvegarder statistiques
        enfants_moyenne = None
        if 'NBRE D\'ENFANTS' in df.columns:
            try:
                enfants_numerique = pd.to_numeric(df['NBRE D\'ENFANTS'], errors='coerce').dropna()
                if not enfants_numerique.empty:
                    enfants_moyenne = enfants_numerique.mean()
            except:
                pass
        
        self.statistiques['personnel_1'] = {
            'total': len(df),
            'age_moyen': ages_valides.mean() if 'ages_valides' in locals() else None,
            'repartition_sexe': df['GENRE'].value_counts().to_dict() if 'GENRE' in df.columns else {},
            'enfants_moyen': enfants_moyenne
        }
    
    def analyser_personnel_enseignant_2(self):
        """Analyse du fichier personnel enseignant 2"""
        print("\n👨‍🏫 ANALYSE DÉTAILLÉE - PERSONNEL ENSEIGNANT 2 (PAR ARRONDISSEMENT)")
        print("=" * 70)
        
        fichier = os.path.join(self.repertoire, "personnel enseignant 2.xlsx")
        excel_file = pd.ExcelFile(fichier)
        
        self.donnees['personnel_2'] = {}
        total_personnel = 0
        
        for onglet in excel_file.sheet_names:
            print(f"\n📋 ARRONDISSEMENT: {onglet}")
            print("-" * 50)
            
            df = pd.read_excel(fichier, sheet_name=onglet)
            self.donnees['personnel_2'][onglet] = df
            
            print(f"👥 Total personnel: {len(df)}")
            total_personnel += len(df)
            
            # Analyse par sexe
            if 'Sexe' in df.columns:
                sexe_stats = df['Sexe'].value_counts()
                print(f"👥 Répartition par sexe:")
                for sexe, count in sexe_stats.items():
                    print(f"  • {sexe}: {count} ({count/len(df)*100:.1f}%)")
            
            # Analyse des âges
            if 'Date de Naissance' in df.columns:
                try:
                    df['Date_Naissance'] = pd.to_datetime(df['Date de Naissance'], errors='coerce')
                    df['Age'] = (datetime.now() - df['Date_Naissance']).dt.days / 365.25
                    ages = df['Age'].dropna()
                    
                    if not ages.empty:
                        print(f"📅 Âge moyen: {ages.mean():.1f} ans")
                        print(f"📅 Répartition âges: {ages.min():.0f}-{ages.max():.0f} ans")
                except:
                    pass
            
            # Analyse niveau d'instruction
            if 'Niveau d\'instruction' in df.columns:
                niveau_stats = df['Niveau d\'instruction'].value_counts()
                print(f"🎓 Niveau d'instruction:")
                for niveau, count in niveau_stats.head(5).items():
                    print(f"  • {niveau}: {count}")
            
            # Analyse fonction
            if 'Fonction' in df.columns:
                fonction_stats = df['Fonction'].value_counts()
                print(f"💼 Fonctions:")
                for fonction, count in fonction_stats.head(5).items():
                    print(f"  • {fonction}: {count}")
        
        print(f"\n📊 RÉSUMÉ PERSONNEL PAR ARRONDISSEMENT:")
        print(f"👥 TOTAL GÉNÉRAL: {total_personnel} agents")
        
        # Sauvegarder statistiques
        self.statistiques['personnel_2'] = {
            'total_general': total_personnel,
            'par_arrondissement': {onglet: len(self.donnees['personnel_2'][onglet]) 
                                  for onglet in excel_file.sheet_names}
        }
    
    def generer_synthese_generale(self):
        """Générer une synthèse générale de toutes les analyses"""
        print("\n📈 SYNTHÈSE GÉNÉRALE IEF LOUGA")
        print("=" * 70)
        
        # Calculs généraux
        total_etablissements = sum([stats['total'] for key, stats in self.statistiques.items() 
                                   if key.startswith('etablissements_')])
        
        total_personnel_1 = self.statistiques.get('personnel_1', {}).get('total', 0)
        total_personnel_2 = self.statistiques.get('personnel_2', {}).get('total_general', 0)
        
        print(f"🏫 ÉTABLISSEMENTS:")
        print(f"  • Total établissements: {total_etablissements}")
        for key, stats in self.statistiques.items():
            if key.startswith('etablissements_'):
                type_etab = key.replace('etablissements_', '')
                print(f"    - {type_etab}: {stats['total']} établissements")
        
        print(f"\n👨‍🏫 PERSONNEL:")
        print(f"  • Personnel fichier 1: {total_personnel_1} agents")
        print(f"  • Personnel fichier 2: {total_personnel_2} agents")
        print(f"  • Total estimé: {total_personnel_1 + total_personnel_2} agents")
        
        # Répartition géographique
        print(f"\n🗺️ RÉPARTITION GÉOGRAPHIQUE:")
        if 'personnel_2' in self.statistiques:
            for arr, count in self.statistiques['personnel_2']['par_arrondissement'].items():
                print(f"  • {arr}: {count} agents")
        
        # Sauvegarder synthèse complète
        synthese = {
            'date_analyse': datetime.now().isoformat(),
            'etablissements': {
                'total': total_etablissements,
                'par_type': {key.replace('etablissements_', ''): stats['total'] 
                           for key, stats in self.statistiques.items() 
                           if key.startswith('etablissements_')}
            },
            'personnel': {
                'fichier_1': total_personnel_1,
                'fichier_2': total_personnel_2,
                'total_estime': total_personnel_1 + total_personnel_2
            },
            'statistiques_detaillees': self.statistiques
        }
        
        # Sauvegarder en JSON
        with open(os.path.join(self.repertoire, 'synthese_ief_louga.json'), 'w', encoding='utf-8') as f:
            json.dump(synthese, f, ensure_ascii=False, indent=2, default=str)
        
        print(f"\n✅ Synthèse sauvegardée: synthese_ief_louga.json")
        return synthese
    
    def generer_rapport_executif(self):
        """Générer un rapport exécutif pour les décideurs"""
        print("\n📋 GÉNÉRATION RAPPORT EXÉCUTIF")
        print("=" * 50)
        
        rapport_file = os.path.join(self.repertoire, 'RAPPORT_EXECUTIF_IEF_LOUGA.txt')
        
        with open(rapport_file, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("RAPPORT EXÉCUTIF - INSPECTION DE L'ÉDUCATION ET DE LA FORMATION (IEF) LOUGA\n")
            f.write("DATA ANALYST INTERNATIONAL\n")
            f.write(f"Date du rapport: {datetime.now().strftime('%d/%m/%Y à %H:%M')}\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("🎯 RÉSUMÉ EXÉCUTIF\n")
            f.write("-" * 20 + "\n")
            f.write("L'IEF de Louga gère un système éducatif complexe avec plusieurs niveaux\n")
            f.write("d'enseignement et un personnel diversifié réparti sur plusieurs arrondissements.\n\n")
            
            # Statistiques clés
            total_etab = sum([stats['total'] for key, stats in self.statistiques.items() 
                             if key.startswith('etablissements_')])
            total_personnel = (self.statistiques.get('personnel_1', {}).get('total', 0) + 
                             self.statistiques.get('personnel_2', {}).get('total_general', 0))
            
            f.write("📊 CHIFFRES CLÉS\n")
            f.write("-" * 15 + "\n")
            f.write(f"• Total établissements: {total_etab}\n")
            f.write(f"• Total personnel: {total_personnel:,} agents\n")
            f.write(f"• Arrondissements couverts: 5\n")
            f.write(f"• Types d'établissements: 5 (Élémentaire, Préscolaire, Daara, Moyen/Secondaire, Formation Professionnelle)\n\n")
            
            f.write("🏫 RÉPARTITION DES ÉTABLISSEMENTS\n")
            f.write("-" * 30 + "\n")
            for key, stats in self.statistiques.items():
                if key.startswith('etablissements_'):
                    type_etab = key.replace('etablissements_', '')
                    f.write(f"• {type_etab}: {stats['total']} établissements\n")
            
            f.write(f"\n👨‍🏫 PERSONNEL PAR ARRONDISSEMENT\n")
            f.write("-" * 35 + "\n")
            if 'personnel_2' in self.statistiques:
                for arr, count in self.statistiques['personnel_2']['par_arrondissement'].items():
                    f.write(f"• {arr}: {count} agents\n")
            
            f.write(f"\n📈 RECOMMANDATIONS\n")
            f.write("-" * 20 + "\n")
            f.write("1. Améliorer la collecte des contacts et emails des directeurs\n")
            f.write("2. Standardiser les formats de données entre les fichiers\n")
            f.write("3. Mettre en place un système de suivi unifié\n")
            f.write("4. Digitaliser complètement la gestion des données\n")
            
        print(f"✅ Rapport exécutif généré: {rapport_file}")
    
    def executer_analyse_complete(self):
        """Exécuter l'analyse complète de tous les fichiers"""
        print("🚀 DÉMARRAGE ANALYSE COMPLÈTE IEF LOUGA")
        print("🎯 Data Analyst International - Analyse Professionnelle")
        print("=" * 70)
        
        try:
            # Analyser chaque fichier
            self.analyser_bd_etablissements()
            self.analyser_personnel_enseignant_1()
            self.analyser_personnel_enseignant_2()
            
            # Générer synthèses
            self.generer_synthese_generale()
            self.generer_rapport_executif()
            
            print(f"\n🎉 ANALYSE TERMINÉE AVEC SUCCÈS!")
            print(f"📊 Fichiers analysés: 3")
            print(f"📄 Rapports générés: 2")
            print(f"💾 Données sauvegardées en JSON")
            
        except Exception as e:
            print(f"❌ ERREUR: {e}")
            import traceback
            traceback.print_exc()

def main():
    analyste = AnalysteIEFLouga()
    analyste.executer_analyse_complete()

if __name__ == "__main__":
    main()
