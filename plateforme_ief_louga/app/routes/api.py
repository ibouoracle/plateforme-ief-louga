#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API Routes - Plateforme IEF Louga
Data Analyst International
"""

from flask import Blueprint, jsonify, request
from flask_login import login_required
from app.models.etablissement import Etablissement
from app.models.personnel import Personnel

api_bp = Blueprint('api', __name__)

@api_bp.route('/stats/dashboard')
@login_required
def dashboard_stats():
    """API pour les statistiques du tableau de bord"""
    stats_etab = Etablissement.get_statistics()
    stats_pers = Personnel.get_statistics()
    
    return jsonify({
        'etablissements': stats_etab,
        'personnel': stats_pers,
        'kpi': {
            'total_etablissements': stats_etab['total'],
            'total_personnel': stats_pers['total'],
            'taux_contact': round(stats_etab['taux_contact'], 1),
            'age_moyen': round(stats_pers['age_moyen'], 1)
        }
    })

@api_bp.route('/etablissements')
@login_required
def api_etablissements():
    """API pour la liste des établissements"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    etablissements = Etablissement.query.paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return jsonify({
        'etablissements': [etab.to_dict() for etab in etablissements.items],
        'total': etablissements.total,
        'pages': etablissements.pages,
        'page_courante': page
    })

@api_bp.route('/personnel')
@login_required
def api_personnel():
    """API pour la liste du personnel"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    personnel = Personnel.query.paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return jsonify({
        'personnel': [pers.to_dict() for pers in personnel.items],
        'total': personnel.total,
        'pages': personnel.pages,
        'page_courante': page
    })

@api_bp.route('/graphiques/etablissements-par-type')
@login_required
def graphique_etablissements_type():
    """Données pour graphique établissements par type"""
    stats = Etablissement.get_statistics()
    
    data = {
        'labels': list(stats['par_type'].keys()),
        'data': list(stats['par_type'].values()),
        'backgroundColor': [
            '#3b82f6',  # Bleu
            '#10b981',  # Vert
            '#f59e0b',  # Orange
            '#ef4444',  # Rouge
            '#8b5cf6'   # Violet
        ]
    }
    
    return jsonify(data)

@api_bp.route('/graphiques/personnel-par-age')
@login_required
def graphique_personnel_age():
    """Données pour graphique personnel par tranche d'âge"""
    stats = Personnel.get_statistics()
    
    data = {
        'labels': list(stats['tranches_age'].keys()),
        'data': list(stats['tranches_age'].values()),
        'backgroundColor': [
            '#74b9ff',
            '#0984e3',
            '#6c5ce7',
            '#a29bfe',
            '#fd79a8'
        ]
    }
    
    return jsonify(data)

@api_bp.route('/search/global')
@login_required
def search_global():
    """Recherche globale dans la base de données"""
    query = request.args.get('q', '').strip()
    
    if len(query) < 2:
        return jsonify({'results': []})
    
    # Recherche établissements
    etablissements = Etablissement.query.filter(
        Etablissement.nom.ilike(f'%{query}%') |
        Etablissement.directeur.ilike(f'%{query}%') |
        Etablissement.commune.ilike(f'%{query}%')
    ).limit(5).all()
    
    # Recherche personnel
    personnel = Personnel.query.filter(
        Personnel.nom.ilike(f'%{query}%') |
        Personnel.prenom.ilike(f'%{query}%') |
        Personnel.lieu_service.ilike(f'%{query}%')
    ).limit(5).all()
    
    results = {
        'etablissements': [
            {
                'id': etab.id,
                'nom': etab.nom,
                'type': etab.type_etablissement,
                'commune': etab.commune,
                'url': f'/etablissements/{etab.id}'
            } for etab in etablissements
        ],
        'personnel': [
            {
                'id': pers.id,
                'nom_complet': pers.nom_complet,
                'fonction': pers.fonction,
                'lieu_service': pers.lieu_service,
                'url': f'/personnel/{pers.id}'
            } for pers in personnel
        ]
    }
    
    return jsonify(results)

# Routes package
from . import __init__
