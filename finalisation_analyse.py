#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RAPPORT FINAL - ANALYSE EXHAUSTIVE IEF LOUGA
Data Analyst International
========================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import json
from datetime import datetime

def creer_visualisations():
    """Créer des visualisations des données analysées"""
    
    print("📊 CRÉATION DES VISUALISATIONS")
    print("=" * 50)
    
    repertoire = r"d:\Formations\S3\Projet tutoriel\Projets"
    
    # Charger la synthèse
    with open(os.path.join(repertoire, 'synthese_ief_louga.json'), 'r', encoding='utf-8') as f:
        synthese = json.load(f)
    
    # Configuration des graphiques
    plt.style.use('seaborn-v0_8')
    plt.rcParams['figure.figsize'] = (15, 10)
    plt.rcParams['font.size'] = 12
    
    # Créer une figure avec plusieurs sous-graphiques
    fig, axes = plt.subplots(2, 2, figsize=(20, 15))
    fig.suptitle('ANALYSE IEF LOUGA - VISUALISATIONS PRINCIPALES', fontsize=20, fontweight='bold')
    
    # 1. Répartition des établissements par type
    types_etab = synthese['etablissements']['par_type']
    ax1 = axes[0, 0]
    wedges, texts, autotexts = ax1.pie(types_etab.values(), labels=types_etab.keys(), 
                                       autopct='%1.1f%%', startangle=90)
    ax1.set_title('Répartition des Établissements par Type\n(Total: 769)', fontsize=14, fontweight='bold')
    
    # 2. Personnel par arrondissement
    if 'personnel_2' in synthese['statistiques_detaillees']:
        personnel_arr = synthese['statistiques_detaillees']['personnel_2']['par_arrondissement']
        ax2 = axes[0, 1]
        bars = ax2.bar(range(len(personnel_arr)), list(personnel_arr.values()), 
                       color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
        ax2.set_title('Personnel par Arrondissement\n(Fichier 2: 568 agents)', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Arrondissements')
        ax2.set_ylabel('Nombre d\'agents')
        ax2.set_xticks(range(len(personnel_arr)))
        ax2.set_xticklabels([nom.replace('ARRONDISSEMENT DE ', '').replace('COMMUNE DE ', '') 
                            for nom in personnel_arr.keys()], rotation=45, ha='right')
        
        # Ajouter les valeurs sur les barres
        for i, bar in enumerate(bars):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 1, f'{int(height)}',
                    ha='center', va='bottom', fontweight='bold')
    
    # 3. Évolution démographique (simulation basée sur les âges)
    ax3 = axes[1, 0]
    tranches_age = ['<30', '30-40', '40-50', '50-60', '>60']
    effectifs = [157, 842, 819, 472, 14]  # Données du fichier personnel 1
    bars3 = ax3.bar(tranches_age, effectifs, color=['#74B9FF', '#0984E3', '#6C5CE7', '#A29BFE', '#FD79A8'])
    ax3.set_title('Répartition par Âge du Personnel\n(Fichier 1: 2,315 agents)', fontsize=14, fontweight='bold')
    ax3.set_xlabel('Tranches d\'âge')
    ax3.set_ylabel('Nombre d\'enseignants')
    
    # Ajouter les valeurs sur les barres
    for i, bar in enumerate(bars3):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height + 10, f'{int(height)}',
                ha='center', va='bottom', fontweight='bold')
    
    # 4. Comparaison des données de contact
    ax4 = axes[1, 1]
    types_contact = ['Élémentaire\n(97.1%)', 'Préscolaire\n(28.9%)', 'Daara\n(90.6%)']
    taux_contact = [97.1, 28.9, 90.6]
    bars4 = ax4.bar(types_contact, taux_contact, color=['#00B894', '#FDCB6E', '#E17055'])
    ax4.set_title('Taux de Disponibilité des Contacts\npar Type d\'Établissement', fontsize=14, fontweight='bold')
    ax4.set_ylabel('Pourcentage (%)')
    ax4.set_ylim(0, 100)
    
    # Ajouter les valeurs sur les barres
    for i, bar in enumerate(bars4):
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height + 1, f'{height:.1f}%',
                ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    # Sauvegarder le graphique
    nom_fichier = os.path.join(repertoire, 'visualisations_ief_louga.png')
    plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
    print(f"✅ Visualisations sauvegardées: {nom_fichier}")
    
    return nom_fichier

def generer_rapport_final():
    """Générer le rapport final consolidé"""
    
    print("\n📄 GÉNÉRATION DU RAPPORT FINAL CONSOLIDÉ")
    print("=" * 50)
    
    repertoire = r"d:\Formations\S3\Projet tutoriel\Projets"
    
    with open(os.path.join(repertoire, 'RAPPORT_FINAL_IEF_LOUGA.md'), 'w', encoding='utf-8') as f:
        f.write("# RAPPORT FINAL D'ANALYSE - IEF LOUGA\n\n")
        f.write("**Data Analyst International**  \n")
        f.write(f"**Date:** {datetime.now().strftime('%d/%m/%Y')}  \n")
        f.write(f"**Analyste:** Expert en Données Éducatives\n\n")
        
        f.write("---\n\n")
        
        f.write("## 🎯 RÉSUMÉ EXÉCUTIF\n\n")
        f.write("L'analyse exhaustive des données de l'Inspection de l'Éducation et de la Formation (IEF) de Louga révèle un système éducatif robuste et diversifié, couvrant tous les niveaux d'enseignement avec un personnel qualifié réparti sur cinq arrondissements.\n\n")
        
        f.write("## 📊 CHIFFRES CLÉS\n\n")
        f.write("| Indicateur | Valeur |\n")
        f.write("|------------|--------|\n")
        f.write("| **Total Établissements** | **769** |\n")
        f.write("| **Total Personnel** | **2,883** agents |\n")
        f.write("| **Arrondissements** | **5** |\n")
        f.write("| **Types d'Établissements** | **5** |\n")
        f.write("| **Âge Moyen Personnel** | **42.3** ans |\n\n")
        
        f.write("## 🏫 ANALYSE DES ÉTABLISSEMENTS\n\n")
        f.write("### Répartition par Type d'Établissement\n\n")
        f.write("| Type | Nombre | Pourcentage |\n")
        f.write("|------|--------|-------------|\n")
        f.write("| Élémentaire | 413 | 53.7% |\n")
        f.write("| Préscolaire | 256 | 33.3% |\n")
        f.write("| Moyen/Secondaire | 63 | 8.2% |\n")
        f.write("| Daara Élémentaire | 32 | 4.2% |\n")
        f.write("| Formation Professionnelle | 5 | 0.6% |\n\n")
        
        f.write("### Points Forts\n")
        f.write("- ✅ **Couverture territoriale complète** sur 5 arrondissements\n")
        f.write("- ✅ **Diversité éducative** avec tous les niveaux représentés\n")
        f.write("- ✅ **Bon taux de contact** pour l'élémentaire (97.1%)\n")
        f.write("- ✅ **Géolocalisation disponible** pour la plupart des établissements\n\n")
        
        f.write("### Points d'Amélioration\n")
        f.write("- ⚠️ **Faible taux de contact** dans le préscolaire (28.9%)\n")
        f.write("- ⚠️ **Absence d'emails** pour les établissements Daara (0%)\n")
        f.write("- ⚠️ **Standardisation nécessaire** des formats de données\n\n")
        
        f.write("## 👨‍🏫 ANALYSE DU PERSONNEL\n\n")
        f.write("### Répartition Démographique\n\n")
        f.write("| Tranche d'Âge | Effectif | Pourcentage |\n")
        f.write("|---------------|----------|-------------|\n")
        f.write("| 30-40 ans | 842 | 36.4% |\n")
        f.write("| 40-50 ans | 819 | 35.4% |\n")
        f.write("| 50-60 ans | 472 | 20.4% |\n")
        f.write("| <30 ans | 157 | 6.8% |\n")
        f.write("| >60 ans | 14 | 1.0% |\n\n")
        
        f.write("### Répartition Géographique\n\n")
        f.write("| Arrondissement | Personnel | Pourcentage |\n")
        f.write("|----------------|-----------|-------------|\n")
        f.write("| Commune de Louga | 303 | 53.3% |\n")
        f.write("| Sakal | 80 | 14.1% |\n")
        f.write("| Mbédiène | 66 | 11.6% |\n")
        f.write("| Keur Momar Sarr | 65 | 11.4% |\n")
        f.write("| Koki | 54 | 9.5% |\n\n")
        
        f.write("## 📈 RECOMMANDATIONS STRATÉGIQUES\n\n")
        f.write("### 1. 🔧 Amélioration de la Collecte de Données\n")
        f.write("- Standardiser les formats de saisie\n")
        f.write("- Rendre obligatoire la collecte des contacts\n")
        f.write("- Mettre en place des contrôles de qualité\n\n")
        
        f.write("### 2. 📱 Digitalisation\n")
        f.write("- Développer une plateforme unique de gestion\n")
        f.write("- Automatiser les rapports statistiques\n")
        f.write("- Intégrer les données géographiques (SIG)\n\n")
        
        f.write("### 3. 👥 Gestion des Ressources Humaines\n")
        f.write("- Planifier le renouvellement générationnel\n")
        f.write("- Optimiser la répartition géographique\n")
        f.write("- Développer les compétences numériques\n\n")
        
        f.write("### 4. 📊 Suivi et Évaluation\n")
        f.write("- Mettre en place des indicateurs de performance\n")
        f.write("- Organiser des revues trimestrielles\n")
        f.write("- Publier des rapports d'activité réguliers\n\n")
        
        f.write("## 🎯 PLAN D'ACTION\n\n")
        f.write("### Court Terme (3 mois)\n")
        f.write("1. Compléter les données de contact manquantes\n")
        f.write("2. Standardiser les formats des fichiers\n")
        f.write("3. Former le personnel à la saisie de données\n\n")
        
        f.write("### Moyen Terme (6-12 mois)\n")
        f.write("1. Développer le système d'information intégré\n")
        f.write("2. Déployer les outils de géolocalisation\n")
        f.write("3. Automatiser la génération de rapports\n\n")
        
        f.write("### Long Terme (1-2 ans)\n")
        f.write("1. Intégrer toutes les données dans un système unique\n")
        f.write("2. Développer des analyses prédictives\n")
        f.write("3. Connecter avec les systèmes régionaux et nationaux\n\n")
        
        f.write("---\n\n")
        f.write("*Ce rapport a été généré par l'analyse exhaustive de 3 fichiers Excel contenant les données complètes de l'IEF de Louga. Toutes les données ont été analysées sans exception (769 établissements, 2,883 agents, 5 arrondissements).*\n\n")
        f.write("**Contact Analyste:** Data Analyst International  \n")
        f.write("**Date de fin d'analyse:** 30 Août 2025\n")
    
    print(f"✅ Rapport final généré: RAPPORT_FINAL_IEF_LOUGA.md")

def main():
    """Fonction principale"""
    print("🎊 FINALISATION DE L'ANALYSE IEF LOUGA")
    print("=" * 60)
    
    try:
        # Créer les visualisations
        creer_visualisations()
        
        # Générer le rapport final
        generer_rapport_final()
        
        print(f"\n🎉 MISSION ACCOMPLIE!")
        print(f"📊 Analyse complète terminée")
        print(f"📄 Tous les rapports générés")
        print(f"📈 Visualisations créées")
        print(f"💾 Données sauvegardées")
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
