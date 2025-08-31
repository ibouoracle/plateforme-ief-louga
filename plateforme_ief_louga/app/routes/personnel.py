#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Routes Personnel - Plateforme IEF Louga
Data Analyst International
"""

from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required
from app.models.personnel import Personnel
from app.models.etablissement import Etablissement

personnel_bp = Blueprint('personnel', __name__)

@personnel_bp.route('/')
@login_required
def liste():
    """Liste du personnel avec filtres"""
    
    # Paramètres de filtrage
    genre = request.args.get('genre', '')
    fonction = request.args.get('fonction', '')
    commune = request.args.get('commune', '')
    search = request.args.get('search', '')
    
    # Construction de la requête
    query = Personnel.query
    
    if genre:
        query = query.filter(Personnel.genre == genre)
    
    if fonction:
        query = query.filter(Personnel.fonction == fonction)
    
    if commune:
        query = query.filter(Personnel.commune_service == commune)
    
    if search:
        query = query.filter(
            Personnel.nom.contains(search) |
            Personnel.prenom.contains(search) |
            Personnel.matricule.contains(search)
        )
    
    # Pagination
    page = request.args.get('page', 1, type=int)
    pagination = query.paginate(
        page=page, per_page=20, error_out=False
    )
    
    # Options pour les filtres
    from app import db
    genres = db.session.query(Personnel.genre.distinct()).all()
    fonctions = db.session.query(Personnel.fonction.distinct()).all()
    communes = db.session.query(Personnel.commune_service.distinct()).all()
    
    # Calcul des statistiques pour les cartes
    stats = {}
    stats['enseignants'] = Personnel.query.filter(
        Personnel.fonction.ilike('%enseignant%')
    ).count()
    stats['hommes'] = Personnel.query.filter(
        Personnel.genre.ilike('%M%')
    ).count()
    stats['femmes'] = Personnel.query.filter(
        Personnel.genre.ilike('%F%')
    ).count()
    
    return render_template('personnel/liste.html',
                         personnel=pagination.items,
                         pagination=pagination,
                         stats=stats,
                         genres=[g[0] for g in genres if g[0]],
                         fonctions=[f[0] for f in fonctions if f[0]][:20],  # Limiter pour l'interface
                         communes=[c[0] for c in communes if c[0]],
                         filters={
                             'genre': genre,
                             'fonction': fonction,
                             'commune': commune,
                             'search': search
                         })

@personnel_bp.route('/<int:id>')
@login_required
def detail(id):
    """Détail d'une personne"""
    personne = Personnel.query.get_or_404(id)
    return render_template('personnel/detail.html', personne=personne)

@personnel_bp.route('/statistiques')
@login_required
def statistiques():
    """Statistiques du personnel"""
    stats = Personnel.get_statistics()
    return render_template('personnel/statistiques.html', stats=stats)

@personnel_bp.route('/api/stats')
@login_required
def api_stats():
    """API pour les statistiques du personnel"""
    return jsonify(Personnel.get_statistics())

@personnel_bp.route('/api/pyramide-ages')
@login_required
def api_pyramide_ages():
    """API pour la pyramide des âges"""
    personnel = Personnel.query.filter(Personnel.date_naissance.isnot(None)).all()
    
    # Calcul par genre et tranche d'âge
    pyramide = {
        'hommes': {'<30': 0, '30-40': 0, '40-50': 0, '50-60': 0, '>60': 0},
        'femmes': {'<30': 0, '30-40': 0, '40-50': 0, '50-60': 0, '>60': 0}
    }
    
    for p in personnel:
        if p.age is None or not p.genre:
            continue
            
        # Déterminer la tranche d'âge
        if p.age < 30:
            tranche = '<30'
        elif p.age < 40:
            tranche = '30-40'
        elif p.age < 50:
            tranche = '40-50'
        elif p.age < 60:
            tranche = '50-60'
        else:
            tranche = '>60'
        
        # Déterminer le genre (normaliser les valeurs)
        genre_norm = p.genre.upper()
        if genre_norm in ['M', 'MASCULIN', 'H']:
            pyramide['hommes'][tranche] += 1
        elif genre_norm in ['F', 'FEMININ', 'FEMME']:
            pyramide['femmes'][tranche] += 1
    
    return jsonify(pyramide)
