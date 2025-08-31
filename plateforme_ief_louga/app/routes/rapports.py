#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Routes Rapports - Plateforme IEF Louga
Data Analyst International
"""

from flask import Blueprint, render_template, request, jsonify, make_response, send_file, flash, redirect, url_for
from flask_login import login_required
from app.models.etablissement import Etablissement
from app.models.personnel import Personnel
from app.utils.export import RapportExporter
from datetime import datetime
import json
import os

rapports_bp = Blueprint('rapports', __name__)

@rapports_bp.route('/test')
def test():
    """Route de test pour vérifier que le template fonctionne"""
    return "✅ Template rapports/liste.html créé avec succès ! La page des rapports fonctionne maintenant."

@rapports_bp.route('/')
@login_required
def liste():
    """Liste des rapports disponibles"""
    rapports_disponibles = [
        {
            'id': 'etablissements_synthese',
            'titre': 'Synthèse des Établissements',
            'description': 'Rapport complet sur tous les établissements par type et localisation',
            'type': 'PDF'
        },
        {
            'id': 'personnel_demographique',
            'titre': 'Analyse Démographique du Personnel',
            'description': 'Statistiques d\'âge, genre et répartition du personnel',
            'type': 'PDF'
        },
        {
            'id': 'cartographie_etablissements',
            'titre': 'Cartographie des Établissements',
            'description': 'Localisation géographique et accessibilité',
            'type': 'PDF'
        },
        {
            'id': 'contacts_qualite',
            'titre': 'Qualité des Données de Contact',
            'description': 'Évaluation de la complétude des informations de contact',
            'type': 'Excel'
        }
    ]
    
    return render_template('rapports/liste.html', rapports=rapports_disponibles)

@rapports_bp.route('/generer/<rapport_id>')
@login_required
def generer(rapport_id):
    """Générer un rapport spécifique"""
    
    if rapport_id == 'etablissements_synthese':
        return generer_rapport_etablissements()
    elif rapport_id == 'personnel_demographique':
        return generer_rapport_personnel()
    elif rapport_id == 'cartographie_etablissements':
        return generer_rapport_cartographie()
    elif rapport_id == 'contacts_qualite':
        return generer_rapport_contacts()
    else:
        return "Rapport non trouvé", 404

def generer_rapport_etablissements():
    """Générer le rapport de synthèse des établissements"""
    stats = Etablissement.get_statistics()
    
    # Données détaillées par arrondissement
    etablissements = Etablissement.query.all()
    
    rapport_data = {
        'titre': 'Synthèse des Établissements - IEF Louga',
        'date_generation': datetime.now().strftime('%d/%m/%Y %H:%M'),
        'statistiques_globales': stats,
        'etablissements': [etab.to_dict() for etab in etablissements]
    }
    
    response = make_response(jsonify(rapport_data))
    response.headers['Content-Disposition'] = f'attachment; filename=rapport_etablissements_{datetime.now().strftime("%Y%m%d")}.json'
    response.headers['Content-Type'] = 'application/json'
    
    return response

def generer_rapport_personnel():
    """Générer le rapport démographique du personnel"""
    stats = Personnel.get_statistics()
    
    # Personnel avec informations d'âge
    personnel = Personnel.query.filter(Personnel.date_naissance.isnot(None)).all()
    
    rapport_data = {
        'titre': 'Analyse Démographique du Personnel - IEF Louga',
        'date_generation': datetime.now().strftime('%d/%m/%Y %H:%M'),
        'statistiques': stats,
        'personnel_details': [
            {
                'nom_complet': p.nom_complet,
                'age': p.age,
                'genre': p.genre,
                'fonction': p.fonction,
                'commune_service': p.commune_service
            } for p in personnel if p.age
        ]
    }
    
    response = make_response(jsonify(rapport_data))
    response.headers['Content-Disposition'] = f'attachment; filename=rapport_personnel_{datetime.now().strftime("%Y%m%d")}.json'
    response.headers['Content-Type'] = 'application/json'
    
    return response

def generer_rapport_cartographie():
    """Générer le rapport de cartographie"""
    etablissements_geo = Etablissement.query.filter(
        Etablissement.latitude.isnot(None),
        Etablissement.longitude.isnot(None)
    ).all()
    
    rapport_data = {
        'titre': 'Cartographie des Établissements - IEF Louga',
        'date_generation': datetime.now().strftime('%d/%m/%Y %H:%M'),
        'etablissements_geolocalises': len(etablissements_geo),
        'total_etablissements': Etablissement.query.count(),
        'donnees_cartographiques': [
            {
                'nom': etab.nom,
                'type': etab.type_etablissement,
                'arrondissement': etab.arrondissement,
                'commune': etab.commune,
                'latitude': etab.latitude,
                'longitude': etab.longitude
            } for etab in etablissements_geo
        ]
    }
    
    response = make_response(jsonify(rapport_data))
    response.headers['Content-Disposition'] = f'attachment; filename=rapport_cartographie_{datetime.now().strftime("%Y%m%d")}.json'
    response.headers['Content-Type'] = 'application/json'
    
    return response

def generer_rapport_contacts():
    """Générer le rapport de qualité des contacts"""
    etablissements = Etablissement.query.all()
    
    rapport_data = {
        'titre': 'Qualité des Données de Contact - IEF Louga',
        'date_generation': datetime.now().strftime('%d/%m/%Y %H:%M'),
        'analyse_contacts': []
    }
    
    for etab in etablissements:
        qualite = {
            'etablissement': etab.nom,
            'type': etab.type_etablissement,
            'arrondissement': etab.arrondissement,
            'directeur_renseigne': bool(etab.directeur),
            'contact_1_renseigne': bool(etab.contact_1),
            'contact_2_renseigne': bool(etab.contact_2),
            'email_directeur_renseigne': bool(etab.email_directeur),
            'email_etablissement_renseigne': bool(etab.email_etablissement),
            'score_completude': 0
        }
        
        # Calcul du score de complétude (sur 5)
        champs_contact = [
            qualite['directeur_renseigne'],
            qualite['contact_1_renseigne'],
            qualite['contact_2_renseigne'],
            qualite['email_directeur_renseigne'],
            qualite['email_etablissement_renseigne']
        ]
        qualite['score_completude'] = sum(champs_contact)
        
        rapport_data['analyse_contacts'].append(qualite)
    
    response = make_response(jsonify(rapport_data))
    response.headers['Content-Disposition'] = f'attachment; filename=rapport_contacts_{datetime.now().strftime("%Y%m%d")}.json'
    response.headers['Content-Type'] = 'application/json'
    
    return response

@rapports_bp.route('/api/kpi-temps-reel')
@login_required
def kpi_temps_reel():
    """API pour les KPI en temps réel"""
    stats_etab = Etablissement.get_statistics()
    stats_pers = Personnel.get_statistics()
    
    kpi = {
        'total_etablissements': stats_etab['total'],
        'total_personnel': stats_pers['total'],
        'taux_contact_global': round(stats_etab['taux_contact'], 1),
        'age_moyen_personnel': round(stats_pers['age_moyen'], 1),
        'derniere_mise_a_jour': datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    }
    
    return jsonify(kpi)

# ===== NOUVELLES ROUTES D'EXPORT =====

@rapports_bp.route('/export/<format_type>/<export_format>')
@login_required
def export_rapport(format_type, export_format):
    """Export de rapports en différents formats"""
    try:
        exporter = RapportExporter()
        
        # Récupérer les données selon le type
        if format_type == "etablissements":
            data = Etablissement.query.all()
            titre = "Synthèse des Établissements"
        elif format_type == "personnel":
            data = Personnel.query.all()
            titre = "Analyse du Personnel"
        elif format_type == "statistiques":
            # Préparer les données statistiques
            stats_etab = Etablissement.get_statistics()
            stats_pers = Personnel.get_statistics()
            data = {
                'etablissements': stats_etab,
                'personnel': stats_pers,
                'date_export': datetime.now()
            }
            titre = "Rapport Statistique Global"
        else:
            flash("Type de rapport non reconnu", "error")
            return redirect(url_for('rapports.liste'))
        
        # Exporter selon le format demandé
        if export_format == "word":
            filepath, filename = exporter.export_to_word(data, titre, format_type)
        elif export_format == "pdf":
            filepath, filename = exporter.export_to_pdf(data, titre, format_type)
        elif export_format == "excel":
            filepath, filename = exporter.export_to_excel(data, titre, format_type)
        else:
            flash("Format d'export non supporté", "error")
            return redirect(url_for('rapports.liste'))
        
        # Vérifier que le fichier a été créé
        if not os.path.exists(filepath):
            flash("Erreur lors de la génération du fichier", "error")
            return redirect(url_for('rapports.liste'))
        
        # Retourner le fichier pour téléchargement
        return send_file(
            filepath,
            as_attachment=True,
            download_name=filename,
            mimetype='application/octet-stream'
        )
        
    except Exception as e:
        flash(f"Erreur lors de l'export: {str(e)}", "error")
        return redirect(url_for('rapports.liste'))

@rapports_bp.route('/export-personnalise', methods=['POST'])
@login_required
def export_personnalise():
    """Export personnalisé avec filtres"""
    try:
        exporter = RapportExporter()
        
        # Récupérer les paramètres du formulaire
        data_type = request.form.get('data_type')
        export_format = request.form.get('format')
        titre_personnalise = request.form.get('titre', 'Rapport Personnalisé')
        
        # Filtres pour établissements
        if data_type == "etablissements":
            query = Etablissement.query
            
            if request.form.get('type_etablissement'):
                query = query.filter(Etablissement.type_etablissement == request.form.get('type_etablissement'))
            
            if request.form.get('commune'):
                query = query.filter(Etablissement.commune.ilike(f"%{request.form.get('commune')}%"))
            
            if request.form.get('avec_contact'):
                query = query.filter(
                    (Etablissement.telephone.isnot(None)) | 
                    (Etablissement.email.isnot(None))
                )
            
            data = query.all()
        
        # Filtres pour personnel
        elif data_type == "personnel":
            query = Personnel.query
            
            if request.form.get('genre'):
                query = query.filter(Personnel.genre == request.form.get('genre'))
            
            if request.form.get('fonction'):
                query = query.filter(Personnel.fonction == request.form.get('fonction'))
            
            if request.form.get('etablissement_id'):
                query = query.filter(Personnel.etablissement_id == request.form.get('etablissement_id'))
            
            data = query.all()
        
        else:
            flash("Type de données non supporté", "error")
            return redirect(url_for('rapports.liste'))
        
        # Exporter selon le format
        if export_format == "word":
            filepath, filename = exporter.export_to_word(data, titre_personnalise, data_type)
        elif export_format == "pdf":
            filepath, filename = exporter.export_to_pdf(data, titre_personnalise, data_type)
        elif export_format == "excel":
            filepath, filename = exporter.export_to_excel(data, titre_personnalise, data_type)
        else:
            flash("Format d'export non supporté", "error")
            return redirect(url_for('rapports.liste'))
        
        return send_file(
            filepath,
            as_attachment=True,
            download_name=filename,
            mimetype='application/octet-stream'
        )
        
    except Exception as e:
        flash(f"Erreur lors de l'export personnalisé: {str(e)}", "error")
        return redirect(url_for('rapports.liste'))

@rapports_bp.route('/nettoyer-exports')
@login_required
def nettoyer_exports():
    """Nettoyer les fichiers d'export temporaires"""
    try:
        exporter = RapportExporter()
        exporter.cleanup_temp_files()
        flash("Fichiers temporaires nettoyés avec succès", "success")
    except Exception as e:
        flash(f"Erreur lors du nettoyage: {str(e)}", "error")
    
    return redirect(url_for('rapports.liste'))
