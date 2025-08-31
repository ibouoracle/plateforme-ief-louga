#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Routes d'Administration - Plateforme IEF Louga
Data Analyst International
Importation et gestion des données
"""

from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import pandas as pd
import os
from datetime import datetime
from app import db
from app.models.etablissement import Etablissement
from app.models.personnel import Personnel

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/')
@login_required
def dashboard():
    """Tableau de bord d'administration"""
    stats = {
        'etablissements': Etablissement.query.count(),
        'personnel': Personnel.query.count(),
        'files_uploaded': 0  # À implémenter
    }
    return render_template('admin/dashboard.html', stats=stats)

@admin_bp.route('/import-excel')
@login_required
def import_excel():
    """Page d'importation des fichiers Excel"""
    stats = {
        'etablissements': Etablissement.query.count(),
        'personnel': Personnel.query.count(),
        'files_uploaded': 0  # À implémenter
    }
    return render_template('admin/import_excel.html', stats=stats)

@admin_bp.route('/import-data', methods=['POST'])
@login_required
def import_data():
    """Importer les données depuis les fichiers Excel existants"""
    try:
        # Chemins des fichiers Excel
        base_dir = os.path.dirname(os.path.dirname(current_app.instance_path))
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
        
        # Importer les établissements
        if os.path.exists(files['etablissements']):
            results['etablissements_added'] = import_etablissements_from_excel(files['etablissements'])
        else:
            results['errors'].append(f"Fichier non trouvé: bd.xlsx")
        
        # Importer le personnel
        for key in ['personnel1', 'personnel2']:
            if os.path.exists(files[key]):
                count = import_personnel_from_excel(files[key])
                results['personnel_added'] += count
            else:
                filename = 'personnel enseignant 1.xlsx' if key == 'personnel1' else 'personnel enseignant 2.xlsx'
                results['errors'].append(f"Fichier non trouvé: {filename}")
        
        if results['errors']:
            flash(f"Importation terminée avec {len(results['errors'])} erreurs", 'warning')
        else:
            flash("Importation réussie !", 'success')
        
        return jsonify(results)
        
    except Exception as e:
        flash(f"Erreur lors de l'importation: {str(e)}", 'error')
        return jsonify({'error': str(e)}), 500

@admin_bp.route('/analyze-excel')
@login_required
def analyze_excel():
    """Analyser la structure des fichiers Excel"""
    try:
        base_dir = os.path.dirname(os.path.dirname(current_app.instance_path))
        files = [
            'bd.xlsx',
            'personnel enseignant 1.xlsx',
            'personnel enseignant 2.xlsx'
        ]
        
        analysis = {}
        
        for filename in files:
            filepath = os.path.join(base_dir, filename)
            if os.path.exists(filepath):
                try:
                    excel_file = pd.ExcelFile(filepath)
                    file_info = {
                        'exists': True,
                        'sheets': excel_file.sheet_names,
                        'data': {}
                    }
                    
                    for sheet_name in excel_file.sheet_names:
                        df = pd.read_excel(filepath, sheet_name=sheet_name)
                        file_info['data'][sheet_name] = {
                            'shape': df.shape,
                            'columns': list(df.columns),
                            'sample_data': df.head(2).to_dict('records') if not df.empty else []
                        }
                    
                    analysis[filename] = file_info
                    
                except Exception as e:
                    analysis[filename] = {
                        'exists': True,
                        'error': str(e)
                    }
            else:
                analysis[filename] = {
                    'exists': False,
                    'error': 'Fichier non trouvé'
                }
        
        return jsonify(analysis)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def import_etablissements_from_excel(filepath):
    """Importer les établissements depuis un fichier Excel"""
    try:
        # Lire le fichier Excel
        excel_file = pd.ExcelFile(filepath)
        
        # Utiliser la première feuille par défaut
        df = pd.read_excel(filepath, sheet_name=excel_file.sheet_names[0])
        
        if df.empty:
            return 0
        
        # Mapper les colonnes
        column_mapping = map_etablissement_columns(df.columns)
        
        count = 0
        for index, row in df.iterrows():
            try:
                nom = get_excel_value(row, column_mapping.get('nom'))
                if not nom:
                    continue
                
                # Vérifier si l'établissement existe déjà
                existing = Etablissement.query.filter_by(nom=nom).first()
                if existing:
                    continue
                
                # Créer le nouvel établissement
                etablissement = Etablissement(
                    nom=nom,
                    type_etablissement=get_excel_value(row, column_mapping.get('type_etablissement')) or 'Public',
                    commune=get_excel_value(row, column_mapping.get('commune')),
                    arrondissement=get_excel_value(row, column_mapping.get('arrondissement')),
                    district=get_excel_value(row, column_mapping.get('district')),
                    zone=get_excel_value(row, column_mapping.get('zone')),
                    adresse=get_excel_value(row, column_mapping.get('adresse')),
                    statut=get_excel_value(row, column_mapping.get('statut')),
                    type_statut=get_excel_value(row, column_mapping.get('type_statut')),
                    cycle=get_excel_value(row, column_mapping.get('cycle')),
                    contact_1=get_excel_value(row, column_mapping.get('contact_1')),
                    contact_2=get_excel_value(row, column_mapping.get('contact_2')),
                    email_directeur=get_excel_value(row, column_mapping.get('email_directeur')),
                    directeur=get_excel_value(row, column_mapping.get('directeur')),
                    latitude=get_excel_float_value(row, column_mapping.get('latitude')),
                    longitude=get_excel_float_value(row, column_mapping.get('longitude'))
                )
                
                db.session.add(etablissement)
                count += 1
                
            except Exception as e:
                current_app.logger.error(f"Erreur ligne {index + 2}: {str(e)}")
                continue
        
        db.session.commit()
        return count
        
    except Exception as e:
        current_app.logger.error(f"Erreur importation établissements: {str(e)}")
        return 0

def import_personnel_from_excel(filepath):
    """Importer le personnel depuis un fichier Excel"""
    try:
        excel_file = pd.ExcelFile(filepath)
        df = pd.read_excel(filepath, sheet_name=excel_file.sheet_names[0])
        
        if df.empty:
            return 0
        
        column_mapping = map_personnel_columns(df.columns)
        
        count = 0
        count_skipped = 0
        for index, row in df.iterrows():
            try:
                nom = get_excel_value(row, column_mapping.get('nom'))
                if not nom:
                    continue
                
                prenom = get_excel_value(row, column_mapping.get('prenom'))
                matricule = get_excel_value(row, column_mapping.get('matricule'))
                
                # Vérifier si le matricule existe déjà (priorité sur le matricule)
                if matricule:
                    existing = Personnel.query.filter_by(matricule=matricule).first()
                    if existing:
                        current_app.logger.info(f"Personnel avec matricule {matricule} existe déjà - ignoré")
                        count_skipped += 1
                        continue
                else:
                    # Si pas de matricule, vérifier par nom/prenom
                    existing = Personnel.query.filter_by(
                        nom=nom, 
                        prenom=prenom or ''
                    ).first()
                    if existing:
                        current_app.logger.info(f"Personnel {nom} {prenom} existe déjà (pas de matricule) - ignoré")
                        count_skipped += 1
                        continue
                
                # Trouver l'établissement
                etablissement = None
                etablissement_nom = get_excel_value(row, column_mapping.get('etablissement_nom'))
                if etablissement_nom:
                    etablissement = Etablissement.query.filter_by(nom=etablissement_nom).first()
                    if not etablissement:
                        # Chercher par correspondance partielle
                        etablissement = Etablissement.query.filter(
                            Etablissement.nom.ilike(f"%{etablissement_nom}%")
                        ).first()                # Créer le nouveau personnel
                current_app.logger.info(f"Création Personnel ligne {index + 2}: matricule={matricule}, nom={nom}, prenom={prenom}")
                personnel = Personnel(
                    nom=nom,
                    prenom=prenom,
                    matricule=matricule,
                    genre=get_excel_value(row, column_mapping.get('genre')) or 'Non spécifié',
                    date_naissance=get_excel_date_value(row, column_mapping.get('date_naissance')),
                    lieu_naissance=get_excel_value(row, column_mapping.get('lieu_naissance')),
                    numero_cni=get_excel_value(row, column_mapping.get('numero_cni')),
                    corps=get_excel_value(row, column_mapping.get('corps')),
                    grade=get_excel_value(row, column_mapping.get('grade')),
                    fonction=get_excel_value(row, column_mapping.get('fonction')) or 'Enseignant',
                    specialite=get_excel_value(row, column_mapping.get('specialite')),
                    lieu_service=get_excel_value(row, column_mapping.get('lieu_service')),
                    commune_service=get_excel_value(row, column_mapping.get('commune_service')),
                    district_service=get_excel_value(row, column_mapping.get('district_service')),
                    diplome_academique=get_excel_value(row, column_mapping.get('diplome_academique')),
                    diplome_professionnel=get_excel_value(row, column_mapping.get('diplome_professionnel')),
                    date_entree_enseignement=get_excel_date_value(row, column_mapping.get('date_entree_enseignement')),
                    arrivee_poste=get_excel_date_value(row, column_mapping.get('arrivee_poste')),
                    situation_matrimoniale=get_excel_value(row, column_mapping.get('situation_matrimoniale')),
                    nombre_enfants=get_excel_int_value(row, column_mapping.get('nombre_enfants')),
                    contact=get_excel_value(row, column_mapping.get('contact')),
                    email=get_excel_value(row, column_mapping.get('email')),
                    etablissement_id=etablissement.id if etablissement else None
                )
                
                db.session.add(personnel)
                count += 1
                
            except Exception as e:
                current_app.logger.error(f"Erreur ligne {index + 2}: {str(e)}")
                continue
        
        db.session.commit()
        current_app.logger.info(f"Import personnel terminé: {count} importés, {count_skipped} ignorés (doublons)")
        return count
        
    except Exception as e:
        current_app.logger.error(f"Erreur importation personnel: {str(e)}")
        db.session.rollback()
        return 0

def map_etablissement_columns(columns):
    """Mapper les colonnes pour les établissements"""
    column_mapping = {}
    columns_lower = [str(col).lower() for col in columns]
    
    mappings = {
        'nom': ['nom', 'etablissement', 'ecole', 'denomination'],
        'type_etablissement': ['type', 'statut', 'categorie', 'cycle'],
        'commune': ['commune', 'localite', 'village'],
        'arrondissement': ['arrondissement', 'dept', 'departement'],
        'district': ['district'],
        'zone': ['zone'],
        'adresse': ['adresse', 'localisation', 'lieu'],
        'statut': ['statut'],
        'type_statut': ['type statut', 'type_statut'],
        'cycle': ['cycle'],
        'contact_1': ['contact_1', 'telephone', 'tel', 'contact', 'numero'],
        'contact_2': ['contact_2', 'telephone2', 'tel2'],
        'email_directeur': ['email_directeur', 'email', 'mail', 'courriel'],
        'directeur': ['directeur', 'responsable', 'chef'],
        'latitude': ['latitude', 'lat', 'geo ref y'],
        'longitude': ['longitude', 'lng', 'long', 'geo ref x']
    }
    
    for field, keywords in mappings.items():
        for i, col in enumerate(columns_lower):
            if any(keyword in col for keyword in keywords):
                column_mapping[field] = columns[i]
                break
                
    return column_mapping

def map_personnel_columns(columns):
    """Mapper les colonnes pour le personnel"""
    column_mapping = {}
    columns_lower = [str(col).lower() for col in columns]
    
    mappings = {
        'nom': ['nom', 'family_name', 'surname'],
        'prenom': ['prenom', 'first_name', 'given_name', 'prénom'],
        'matricule': ['matricule', 'id', 'number'],
        'genre': ['genre', 'sexe', 'gender', 'sex'],
        'date_naissance': ['date_naissance', 'date naissance', 'date de naissance', 'naissance', 'birth'],
        'lieu_naissance': ['lieu_naissance', 'lieu naissance', 'lieu de naissance', 'lieu naiss'],
        'numero_cni': ['numero_cni', 'cni', 'numero cni', 'carte'],
        'corps': ['corps', 'category'],
        'grade': ['grade', 'echelon', 'level', 'grade/echelon'],
        'fonction': ['fonction', 'poste', 'job', 'role'],
        'specialite': ['specialite', 'matiere', 'discipline', 'subject', 'spécialité'],
        'lieu_service': ['lieu_service', 'lieu de service', 'etablissement', 'ecole', 'school'],
        'commune_service': ['commune_service', 'commune', 'localite'],
        'district_service': ['district_service', 'district'],
        'diplome_academique': ['diplome_academique', 'diplom acad', 'diplome academique'],
        'diplome_professionnel': ['diplome_professionnel', 'diplom prof', 'diplome professionnel'],
        'date_entree_enseignement': ['date_entree_enseignement', "date d'entree dans l'enseignement", "date d'entrée"],
        'arrivee_poste': ['arrivee_poste', 'arrivee au poste', 'arrivée'],
        'situation_matrimoniale': ['situation_matrimoniale', 'sit matrimoniale', 'matrimoniale'],
        'nombre_enfants': ['nombre_enfants', "nbre d'enfants", 'enfants'],
        'contact': ['contact', 'telephone', 'tel', 'numero'],
        'email': ['email', 'mail', 'courriel'],
        'etablissement_nom': ['etablissement', 'ecole', 'school', 'lieu de service']
    }
    
    for field, keywords in mappings.items():
        for i, col in enumerate(columns_lower):
            if any(keyword in col for keyword in keywords):
                column_mapping[field] = columns[i]
                break
                
    return column_mapping

def get_excel_value(row, column):
    """Récupérer une valeur de la ligne en gérant les valeurs nulles"""
    if column is None or column not in row.index:
        return None
    
    value = row[column]
    if pd.isna(value) or value == '' or str(value).strip() == '':
        return None
    
    return str(value).strip()

def get_excel_float_value(row, column):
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

def get_excel_date_value(row, column):
    """Récupérer une valeur date de la ligne"""
    if column is None or column not in row.index:
        return None
    
    value = row[column]
    if pd.isna(value):
        return None
    
    try:
        # Si c'est déjà un datetime pandas
        if hasattr(value, 'date'):
            return value.date()
        # Si c'est une chaîne, essayer de la parser
        if isinstance(value, str):
            from datetime import datetime
            # Essayer plusieurs formats de date
            for fmt in ['%Y-%m-%d', '%d/%m/%Y', '%d-%m-%Y', '%Y/%m/%d']:
                try:
                    return datetime.strptime(value.strip(), fmt).date()
                except ValueError:
                    continue
        return None
    except (ValueError, TypeError):
        return None

def get_excel_int_value(row, column):
    """Récupérer une valeur entière de la ligne"""
    if column is None or column not in row.index:
        return None
    
    value = row[column]
    if pd.isna(value):
        return None
    
    try:
        return int(float(value))  # float() d'abord pour gérer les décimaux
    except (ValueError, TypeError):
        return None
