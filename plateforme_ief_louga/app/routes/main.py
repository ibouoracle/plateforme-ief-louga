#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Routes principales - Plateforme IEF Louga
Data Analyst International
"""

from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from flask_login import login_required
from app.models.etablissement import Etablissement
from app.models.personnel import Personnel

main_bp = Blueprint('main', __name__)

@main_bp.route('/index')
@login_required
def index():
    """Page d'accueil - redirige vers le dashboard"""
    return redirect(url_for('main.dashboard'))

@main_bp.route('/')
@main_bp.route('/dashboard')
@login_required
def dashboard():
    """Tableau de bord principal"""
    
    # Statistiques des établissements
    stats_etablissements = Etablissement.get_statistics()
    
    # Statistiques du personnel
    stats_personnel = Personnel.get_statistics()
    
    # KPI principaux
    kpi = {
        'total_etablissements': stats_etablissements['total'],
        'total_personnel': stats_personnel['total'],
        'taux_contact': round(stats_etablissements['taux_contact'], 1),
        'age_moyen_personnel': round(stats_personnel['age_moyen'], 1)
    }
    
    return render_template('dashboard.html', 
                         kpi=kpi,
                         stats_etablissements=stats_etablissements,
                         stats_personnel=stats_personnel)

@main_bp.route('/carte')
@login_required
def carte():
    """Page de cartographie"""
    return render_template('carte.html')

@main_bp.route('/api/etablissements/geojson')
@login_required
def etablissements_geojson():
    """API pour obtenir les établissements au format GeoJSON"""
    etablissements = Etablissement.query.filter(
        Etablissement.latitude.isnot(None),
        Etablissement.longitude.isnot(None)
    ).all()
    
    features = []
    for etab in etablissements:
        feature = {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [etab.longitude, etab.latitude]
            },
            "properties": {
                "id": etab.id,
                "nom": etab.nom,
                "type": etab.type_etablissement,
                "arrondissement": etab.arrondissement,
                "commune": etab.commune,
                "directeur": etab.directeur,
                "contact": etab.contact_1
            }
        }
        features.append(feature)
    
    geojson = {
        "type": "FeatureCollection",
        "features": features
    }
    
    return jsonify(geojson)

@main_bp.route('/search')
@login_required
def search():
    """Recherche globale"""
    query = request.args.get('q', '')
    
    if not query:
        return jsonify({'results': []})
    
    # Recherche dans les établissements
    etablissements = Etablissement.query.filter(
        Etablissement.nom.contains(query) |
        Etablissement.commune.contains(query) |
        Etablissement.arrondissement.contains(query)
    ).limit(10).all()
    
    # Recherche dans le personnel
    personnel = Personnel.query.filter(
        Personnel.nom.contains(query) |
        Personnel.prenom.contains(query) |
        Personnel.lieu_service.contains(query)
    ).limit(10).all()
    
    results = {
        'etablissements': [etab.to_dict() for etab in etablissements],
        'personnel': [pers.to_dict() for pers in personnel]
    }
    
    return jsonify(results)
