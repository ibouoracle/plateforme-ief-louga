#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur de Cahier des Charges - Plateforme IEF Louga
Data Analyst & Chef de Projet International
"""

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.shared import OxmlElement, qn
import os
from datetime import datetime

def creer_cahier_charges():
    """Créer le cahier des charges complet au format Word"""
    
    print("📋 CRÉATION DU CAHIER DES CHARGES")
    print("=" * 50)
    
    # Créer le document Word
    doc = Document()
    
    # Configuration des styles
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)
    
    # Page de garde
    title = doc.add_heading('CAHIER DES CHARGES', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_heading('PLATEFORME DE GESTION ÉDUCATIVE IEF LOUGA', 1)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Informations du projet
    info_table = doc.add_table(rows=6, cols=2)
    info_table.style = 'Table Grid'
    
    info_data = [
        ['Projet', 'Système d\'Information Éducative IEF Louga'],
        ['Client', 'Inspection de l\'Éducation et de la Formation - Louga'],
        ['Chef de Projet', 'Data Analyst International'],
        ['Date', datetime.now().strftime('%d/%m/%Y')],
        ['Version', '1.0'],
        ['Statut', 'Final']
    ]
    
    for row_idx, (key, value) in enumerate(info_data):
        info_table.cell(row_idx, 0).text = key
        info_table.cell(row_idx, 1).text = value
        info_table.cell(row_idx, 0).paragraphs[0].runs[0].font.bold = True
    
    doc.add_page_break()
    
    # TABLE DES MATIÈRES
    doc.add_heading('TABLE DES MATIÈRES', 1)
    toc_items = [
        '1. CONTEXTE ET ENJEUX',
        '2. ANALYSE DE L\'EXISTANT', 
        '3. OBJECTIFS DU PROJET',
        '4. PÉRIMÈTRE FONCTIONNEL',
        '5. SPÉCIFICATIONS TECHNIQUES',
        '6. ARCHITECTURE DE LA SOLUTION',
        '7. INTERFACES UTILISATEUR',
        '8. SÉCURITÉ ET PERFORMANCE',
        '9. PLANNING ET LIVRABLES',
        '10. BUDGET ET RESSOURCES'
    ]
    
    for item in toc_items:
        p = doc.add_paragraph(item)
        p.style = 'List Number'
    
    doc.add_page_break()
    
    # 1. CONTEXTE ET ENJEUX
    doc.add_heading('1. CONTEXTE ET ENJEUX', 1)
    
    doc.add_heading('1.1 Contexte Organisationnel', 2)
    context_text = """L'Inspection de l'Éducation et de la Formation (IEF) de Louga gère un écosystème éducatif complexe comprenant :

• 769 établissements répartis sur 5 arrondissements
• 2,883 agents du personnel éducatif
• 5 types d'enseignement (Élémentaire, Préscolaire, Daara, Moyen/Secondaire, Formation Professionnelle)
• Une couverture territoriale de 18 communes

L'analyse exhaustive des données existantes révèle des défis majeurs de centralisation, standardisation et exploitation des informations éducatives."""
    
    doc.add_paragraph(context_text)
    
    doc.add_heading('1.2 Problématiques Identifiées', 2)
    problemes = [
        'Données dispersées dans multiples fichiers Excel non standardisés',
        'Absence de système centralisé de gestion des informations',
        'Difficultés de génération de rapports consolidés en temps réel',
        'Taux de contact incomplet (28.9% pour le préscolaire)',
        'Manque d\'outils de visualisation et d\'analyse des données',
        'Processus manuels chronophages et sources d\'erreurs'
    ]
    
    for probleme in problemes:
        doc.add_paragraph(f'• {probleme}', style='List Bullet')
    
    doc.add_heading('1.3 Enjeux Stratégiques', 2)
    enjeux_text = """La modernisation du système d'information de l'IEF Louga répond à des enjeux stratégiques majeurs :

• Amélioration de la gouvernance éducative
• Optimisation de la prise de décision basée sur les données
• Renforcement du pilotage opérationnel
• Amélioration de la qualité du service public éducatif
• Préparation à la transformation numérique du secteur éducatif sénégalais"""
    
    doc.add_paragraph(enjeux_text)
    
    # 2. ANALYSE DE L'EXISTANT
    doc.add_heading('2. ANALYSE DE L\'EXISTANT', 1)
    
    doc.add_heading('2.1 État des Lieux Technique', 2)
    
    # Tableau des données existantes
    existing_table = doc.add_table(rows=4, cols=4)
    existing_table.style = 'Table Grid'
    
    headers = ['Fichier', 'Contenu', 'Volume', 'Qualité']
    for col_idx, header in enumerate(headers):
        existing_table.cell(0, col_idx).text = header
        existing_table.cell(0, col_idx).paragraphs[0].runs[0].font.bold = True
    
    data_existing = [
        ['bd.xlsx', 'Base établissements (5 onglets)', '769 établissements', 'Bonne (97% contacts)'],
        ['personnel_1.xlsx', 'Personnel principal', '2,315 agents', 'Excellente'],
        ['personnel_2.xlsx', 'Personnel par arrondissement', '568 agents', 'Très bonne']
    ]
    
    for row_idx, row_data in enumerate(data_existing, 1):
        for col_idx, cell_data in enumerate(row_data):
            existing_table.cell(row_idx, col_idx).text = cell_data
    
    doc.add_heading('2.2 Analyse des Forces et Faiblesses', 2)
    
    forces_text = """FORCES IDENTIFIÉES :
• Richesse des données collectées (769 établissements, 2,883 agents)
• Couverture géographique complète (5 arrondissements)
• Personnel expérimenté (âge moyen 42.3 ans)
• Géolocalisation disponible pour la majorité des établissements"""
    
    doc.add_paragraph(forces_text)
    
    faiblesses_text = """FAIBLESSES IDENTIFIÉES :
• Formats non standardisés entre fichiers
• Absence de système centralisé
• Données de contact incomplètes (préscolaire : 28.9%)
• Pas d'interface utilisateur dédiée
• Génération manuelle des rapports"""
    
    doc.add_paragraph(faiblesses_text)
    
    # 3. OBJECTIFS DU PROJET
    doc.add_heading('3. OBJECTIFS DU PROJET', 1)
    
    doc.add_heading('3.1 Objectif Général', 2)
    objectif_general = """Développer une plateforme web moderne, professionnelle et intuitive pour la gestion centralisée des données éducatives de l'IEF Louga, permettant la visualisation, l'analyse et le pilotage efficace du système éducatif local."""
    
    doc.add_paragraph(objectif_general)
    
    doc.add_heading('3.2 Objectifs Spécifiques', 2)
    objectifs_specifiques = [
        'Centraliser toutes les données éducatives dans une base unique',
        'Développer des tableaux de bord interactifs avec filtres dynamiques',
        'Automatiser la génération de rapports statistiques',
        'Fournir une interface responsive et ergonomique',
        'Mettre en place un système de géolocalisation des établissements',
        'Implémenter des fonctionnalités de recherche et export avancées',
        'Assurer la sécurité et l\'intégrité des données'
    ]
    
    for obj in objectifs_specifiques:
        doc.add_paragraph(f'• {obj}', style='List Bullet')
    
    # 4. PÉRIMÈTRE FONCTIONNEL
    doc.add_heading('4. PÉRIMÈTRE FONCTIONNEL', 1)
    
    doc.add_heading('4.1 Modules Fonctionnels', 2)
    
    # Tableau des modules
    modules_table = doc.add_table(rows=7, cols=3)
    modules_table.style = 'Table Grid'
    
    module_headers = ['Module', 'Fonctionnalités', 'Priorité']
    for col_idx, header in enumerate(module_headers):
        modules_table.cell(0, col_idx).text = header
        modules_table.cell(0, col_idx).paragraphs[0].runs[0].font.bold = True
    
    modules_data = [
        ['Tableau de Bord', 'KPI, graphiques, filtres dynamiques', 'Critique'],
        ['Gestion Établissements', 'CRUD, recherche, géolocalisation', 'Critique'],
        ['Gestion Personnel', 'Profils, statistiques démographiques', 'Important'],
        ['Rapports', 'Génération automatique, export PDF/Excel', 'Important'],
        ['Administration', 'Gestion utilisateurs, paramétrage', 'Important'],
        ['API', 'Services web, intégration externe', 'Souhaitable']
    ]
    
    for row_idx, row_data in enumerate(modules_data, 1):
        for col_idx, cell_data in enumerate(row_data):
            modules_table.cell(row_idx, col_idx).text = cell_data
    
    doc.add_heading('4.2 Fonctionnalités Détaillées', 2)
    
    doc.add_heading('4.2.1 Tableau de Bord Principal', 3)
    dashboard_features = [
        'Vue d\'ensemble avec KPI essentiels (nombre d\'établissements, personnel, etc.)',
        'Graphiques interactifs (camemberts, barres, courbes)',
        'Filtres par arrondissement, type d\'établissement, période',
        'Cartes géographiques avec marqueurs d\'établissements',
        'Alertes et notifications pour données manquantes',
        'Export des visualisations en images haute résolution'
    ]
    
    for feature in dashboard_features:
        doc.add_paragraph(f'• {feature}', style='List Bullet')
    
    doc.add_heading('4.2.2 Gestion des Établissements', 3)
    etablissements_features = [
        'Liste paginée avec recherche multicritères',
        'Fiches détaillées par établissement',
        'Cartographie interactive avec géolocalisation',
        'Gestion des contacts et informations administratives',
        'Historique des modifications',
        'Import/Export en masse'
    ]
    
    for feature in etablissements_features:
        doc.add_paragraph(f'• {feature}', style='List Bullet')
    
    doc.add_heading('4.2.3 Gestion du Personnel', 3)
    personnel_features = [
        'Annuaire complet du personnel éducatif',
        'Statistiques démographiques avancées',
        'Répartition par arrondissement et établissement',
        'Gestion des carrières et formations',
        'Analyse des pyramides d\'âges',
        'Suivi des effectifs par spécialité'
    ]
    
    for feature in personnel_features:
        doc.add_paragraph(f'• {feature}', style='List Bullet')
    
    # 5. SPÉCIFICATIONS TECHNIQUES
    doc.add_heading('5. SPÉCIFICATIONS TECHNIQUES', 1)
    
    doc.add_heading('5.1 Architecture Technique', 2)
    
    # Tableau stack technique
    tech_table = doc.add_table(rows=7, cols=3)
    tech_table.style = 'Table Grid'
    
    tech_headers = ['Composant', 'Technologie', 'Justification']
    for col_idx, header in enumerate(tech_headers):
        tech_table.cell(0, col_idx).text = header
        tech_table.cell(0, col_idx).paragraphs[0].runs[0].font.bold = True
    
    tech_data = [
        ['Backend', 'Python Flask', 'Flexibilité, rapidité développement'],
        ['Base de Données', 'PostgreSQL', 'Robustesse, performance, spatial'],
        ['Frontend', 'HTML5/CSS3/JavaScript', 'Standards web, responsive'],
        ['Visualisation', 'Chart.js, Leaflet', 'Interactivité, cartes'],
        ['UI Framework', 'Bootstrap 5', 'Design moderne, responsive'],
        ['Déploiement', 'Docker + Nginx', 'Portabilité, performance']
    ]
    
    for row_idx, row_data in enumerate(tech_data, 1):
        for col_idx, cell_data in enumerate(row_data):
            tech_table.cell(row_idx, col_idx).text = cell_data
    
    doc.add_heading('5.2 Exigences Non-Fonctionnelles', 2)
    
    exigences_text = """PERFORMANCE :
• Temps de réponse < 3 secondes pour les requêtes standard
• Support de 50 utilisateurs simultanés minimum
• Base de données optimisée pour 100,000+ enregistrements

SÉCURITÉ :
• Authentification sécurisée (sessions, hashage mots de passe)
• Gestion des rôles et permissions granulaires
• Chiffrement des données sensibles
• Logs d'audit des actions utilisateurs

ERGONOMIE :
• Interface responsive (mobile, tablette, desktop)
• Navigation intuitive avec breadcrumbs
• Messages d'aide contextuels
• Accessibilité conforme RGAA"""
    
    doc.add_paragraph(exigences_text)
    
    # 6. ARCHITECTURE DE LA SOLUTION
    doc.add_heading('6. ARCHITECTURE DE LA SOLUTION', 1)
    
    doc.add_heading('6.1 Architecture Applicative', 2)
    
    architecture_text = """COUCHE PRÉSENTATION :
• Interface web responsive avec navigation horizontale
• Tableaux de bord interactifs avec filtres
• Formulaires de saisie avec validation
• Exports PDF et Excel

COUCHE MÉTIER :
• API REST pour les services de données
• Moteur de rapports automatisés
• Services de géolocalisation
• Gestion des permissions

COUCHE DONNÉES :
• Base PostgreSQL avec extensions spatiales
• Migration des données Excel existantes
• Système de sauvegarde automatique
• Réplication pour haute disponibilité"""
    
    doc.add_paragraph(architecture_text)
    
    doc.add_heading('6.2 Modèle de Données', 2)
    
    modele_text = """ENTITÉS PRINCIPALES :
• Établissements (id, nom, type, arrondissement, coordonnées GPS)
• Personnel (id, matricule, nom, âge, fonction, établissement)
• Arrondissements (id, nom, chef-lieu, superficie)
• Communes (id, nom, arrondissement, population)
• Contacts (id, type, valeur, entité_liée)

RELATIONS :
• Un arrondissement contient plusieurs communes
• Une commune héberge plusieurs établissements
• Un établissement emploie plusieurs personnels
• Un personnel peut avoir plusieurs contacts"""
    
    doc.add_paragraph(modele_text)
    
    # 7. INTERFACES UTILISATEUR
    doc.add_heading('7. INTERFACES UTILISATEUR', 1)
    
    doc.add_heading('7.1 Charte Graphique', 2)
    
    charte_text = """DESIGN SYSTEM :
• Palette de couleurs : Bleu professionnel (#2563eb), vert éducation (#059669)
• Typographie : Roboto/Inter pour lisibilité optimale
• Composants Material Design adaptés
• Icônes FontAwesome pour cohérence visuelle

PRINCIPES UX :
• Navigation intuitive avec maximum 3 clics
• Feedback visuel immédiat pour toutes les actions
• Responsive design mobile-first
• Temps de chargement optimisés
• Accessibilité WCAG 2.1 AA"""
    
    doc.add_paragraph(charte_text)
    
    doc.add_heading('7.2 Navigation Principale', 2)
    
    navigation_text = """BARRE DE NAVIGATION HORIZONTALE :
• Accueil / Tableau de Bord
• Établissements (avec sous-menus par type)
• Personnel (annuaire, statistiques)
• Rapports (génération, historique)
• Cartographie (vue géographique)
• Administration (paramètres, utilisateurs)
• Profil utilisateur (déconnexion, préférences)"""
    
    doc.add_paragraph(navigation_text)
    
    # 8. SÉCURITÉ ET PERFORMANCE
    doc.add_heading('8. SÉCURITÉ ET PERFORMANCE', 1)
    
    securite_text = """SÉCURITÉ :
• Authentification multi-niveaux (admin, gestionnaire, consultant)
• Chiffrement SSL/TLS pour toutes les communications
• Protection contre injections SQL et XSS
• Gestion de sessions sécurisées
• Backup automatique quotidien des données

PERFORMANCE :
• Cache Redis pour optimisation des requêtes
• Compression des assets (CSS/JS)
• CDN pour ressources statiques
• Indexation optimisée de la base de données
• Monitoring applicatif avec alertes"""
    
    doc.add_paragraph(securite_text)
    
    # 9. PLANNING ET LIVRABLES
    doc.add_heading('9. PLANNING ET LIVRABLES', 1)
    
    # Tableau planning
    planning_table = doc.add_table(rows=7, cols=4)
    planning_table.style = 'Table Grid'
    
    planning_headers = ['Phase', 'Durée', 'Livrables', 'Jalons']
    for col_idx, header in enumerate(planning_headers):
        planning_table.cell(0, col_idx).text = header
        planning_table.cell(0, col_idx).paragraphs[0].runs[0].font.bold = True
    
    planning_data = [
        ['Analyse & Conception', '2 semaines', 'Spéc. techniques, maquettes', 'Validation conception'],
        ['Développement Backend', '3 semaines', 'API, base de données', 'Tests unitaires'],
        ['Développement Frontend', '3 semaines', 'Interfaces, tableaux de bord', 'Tests intégration'],
        ['Migration Données', '1 semaine', 'Scripts ETL, validation', 'Données migrées'],
        ['Tests & Qualité', '2 semaines', 'Tests utilisateurs, corrections', 'Recette fonctionnelle'],
        ['Déploiement', '1 semaine', 'Mise en production, formation', 'Go-live']
    ]
    
    for row_idx, row_data in enumerate(planning_data, 1):
        for col_idx, cell_data in enumerate(row_data):
            planning_table.cell(row_idx, col_idx).text = cell_data
    
    # 10. BUDGET ET RESSOURCES
    doc.add_heading('10. BUDGET ET RESSOURCES', 1)
    
    budget_text = """ÉQUIPE PROJET :
• Chef de Projet / Architecte : 1 FTE
• Développeur Senior Python/Flask : 1 FTE  
• Développeur Frontend : 1 FTE
• Analyste Données : 0.5 FTE

DURÉE TOTALE : 12 semaines

BUDGET ESTIMÉ :
• Développement : 60,000 €
• Infrastructure : 5,000 €
• Formation : 3,000 €
• Maintenance 1 an : 12,000 €

TOTAL PROJET : 80,000 €"""
    
    doc.add_paragraph(budget_text)
    
    # CONCLUSION
    doc.add_heading('CONCLUSION', 1)
    
    conclusion_text = """Ce cahier des charges définit les spécifications complètes pour le développement d'une plateforme moderne de gestion éducative pour l'IEF Louga. La solution proposée répond aux enjeux identifiés lors de l'analyse exhaustive des données existantes et permettra une transformation numérique efficace du système d'information éducatif.

Le projet s'appuie sur des technologies éprouvées (Flask, PostgreSQL, Bootstrap) pour garantir robustesse, évolutivité et maintenabilité à long terme. L'approche par phases permet une livraison progressive et une validation continue avec les utilisateurs finaux.

La réussite de ce projet contribuera significativement à l'amélioration de la gouvernance éducative locale et constituera un modèle pour d'autres IEF du Sénégal."""
    
    doc.add_paragraph(conclusion_text)
    
    # Sauvegarder le document
    repertoire = r"d:\Formations\S3\Projet tutoriel\Projets"
    nom_fichier = os.path.join(repertoire, "CAHIER_CHARGES_PLATEFORME_IEF_LOUGA.docx")
    doc.save(nom_fichier)
    
    print(f"✅ Cahier des charges généré: {nom_fichier}")
    return nom_fichier

def main():
    try:
        fichier = creer_cahier_charges()
        print(f"\n🎉 CAHIER DES CHARGES CRÉÉ AVEC SUCCÈS!")
        print(f"📄 Fichier: CAHIER_CHARGES_PLATEFORME_IEF_LOUGA.docx")
        print(f"📊 Pages: ~15 pages")
        print(f"🎯 Prêt pour validation et début du développement")
    except ImportError:
        print("❌ Module python-docx non installé")
        print("Installation en cours...")
        import subprocess
        subprocess.run([sys.executable, "-m", "pip", "install", "python-docx"])
        print("✅ Réessayez maintenant")
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    main()
