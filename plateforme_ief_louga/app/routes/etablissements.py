#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Routes Établissements - Plateforme IEF Louga
Data Analyst International
"""

from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models.etablissement import Etablissement
from app import db

etablissements_bp = Blueprint('etablissements', __name__)

@etablissements_bp.route('/')
@login_required
def liste():
    """Liste des établissements avec filtres"""
    
    # Paramètres de filtrage
    type_etab = request.args.get('type', '')
    arrondissement = request.args.get('arrondissement', '')
    commune = request.args.get('commune', '')
    search = request.args.get('search', '')
    
    # Construction de la requête
    query = Etablissement.query
    
    if type_etab:
        query = query.filter(Etablissement.type_etablissement == type_etab)
    
    if arrondissement:
        query = query.filter(Etablissement.arrondissement == arrondissement)
    
    if commune:
        query = query.filter(Etablissement.commune == commune)
    
    if search:
        query = query.filter(
            Etablissement.nom.contains(search) |
            Etablissement.directeur.contains(search)
        )
    
    # Pagination
    page = request.args.get('page', 1, type=int)
    pagination = query.paginate(
        page=page, per_page=20, error_out=False
    )
    
    # Options pour les filtres
    types = db.session.query(Etablissement.type_etablissement.distinct()).all()
    arrondissements = db.session.query(Etablissement.arrondissement.distinct()).all()
    communes = db.session.query(Etablissement.commune.distinct()).all()
    
    # Calcul des statistiques pour les cartes
    stats = {}
    stats['avec_contact'] = Etablissement.query.filter(
        Etablissement.contact_1.isnot(None)
    ).count()
    stats['publics'] = Etablissement.query.filter(
        Etablissement.statut.ilike('%public%')
    ).count()
    stats['prives'] = Etablissement.query.filter(
        Etablissement.statut.ilike('%privé%')
    ).count()
    
    return render_template('etablissements/liste.html',
                         etablissements=pagination.items,
                         pagination=pagination,
                         stats=stats,
                         types=[t[0] for t in types],
                         arrondissements=[a[0] for a in arrondissements if a[0]],
                         communes=[c[0] for c in communes if c[0]],
                         filters={
                             'type': type_etab,
                             'arrondissement': arrondissement,
                             'commune': commune,
                             'search': search
                         })

@etablissements_bp.route('/<int:id>')
@login_required
def detail(id):
    """Détail d'un établissement"""
    etablissement = Etablissement.query.get_or_404(id)
    return render_template('etablissements/detail.html', etablissement=etablissement)

@etablissements_bp.route('/nouveau', methods=['GET', 'POST'])
@login_required
def nouveau():
    """Créer un nouvel établissement"""
    if not current_user.has_permission('write'):
        flash('Permission insuffisante', 'error')
        return redirect(url_for('etablissements.liste'))
    
    if request.method == 'POST':
        etablissement = Etablissement(
            nom=request.form.get('nom'),
            type_etablissement=request.form.get('type_etablissement'),
            arrondissement=request.form.get('arrondissement'),
            commune=request.form.get('commune'),
            district=request.form.get('district'),
            adresse=request.form.get('adresse'),
            directeur=request.form.get('directeur'),
            contact_1=request.form.get('contact_1'),
            email_directeur=request.form.get('email_directeur'),
            statut=request.form.get('statut')
        )
        
        # Géolocalisation si fournie
        if request.form.get('latitude') and request.form.get('longitude'):
            etablissement.latitude = float(request.form.get('latitude'))
            etablissement.longitude = float(request.form.get('longitude'))
        
        db.session.add(etablissement)
        db.session.commit()
        
        flash('Établissement créé avec succès', 'success')
        return redirect(url_for('etablissements.detail', id=etablissement.id))
    
    return render_template('etablissements/nouveau.html')

@etablissements_bp.route('/<int:id>/modifier', methods=['GET', 'POST'])
@login_required
def modifier(id):
    """Modifier un établissement"""
    if not current_user.has_permission('write'):
        flash('Permission insuffisante', 'error')
        return redirect(url_for('etablissements.detail', id=id))
    
    etablissement = Etablissement.query.get_or_404(id)
    
    if request.method == 'POST':
        etablissement.nom = request.form.get('nom')
        etablissement.type_etablissement = request.form.get('type_etablissement')
        etablissement.arrondissement = request.form.get('arrondissement')
        etablissement.commune = request.form.get('commune')
        etablissement.district = request.form.get('district')
        etablissement.adresse = request.form.get('adresse')
        etablissement.directeur = request.form.get('directeur')
        etablissement.contact_1 = request.form.get('contact_1')
        etablissement.email_directeur = request.form.get('email_directeur')
        etablissement.statut = request.form.get('statut')
        
        # Géolocalisation
        if request.form.get('latitude') and request.form.get('longitude'):
            etablissement.latitude = float(request.form.get('latitude'))
            etablissement.longitude = float(request.form.get('longitude'))
        
        db.session.commit()
        flash('Établissement modifié avec succès', 'success')
        return redirect(url_for('etablissements.detail', id=id))
    
    return render_template('etablissements/modifier.html', etablissement=etablissement)

@etablissements_bp.route('/api/stats')
@login_required
def api_stats():
    """API pour les statistiques des établissements"""
    return jsonify(Etablissement.get_statistics())

@etablissements_bp.route('/api/liste')
@login_required
def api_liste():
    """API pour obtenir la liste des établissements (pour les filtres)"""
    etablissements = Etablissement.query.order_by(Etablissement.nom).all()
    return jsonify([
        {
            'id': etab.id,
            'nom': etab.nom,
            'type': etab.type_etablissement,
            'commune': etab.commune
        }
        for etab in etablissements
    ])
