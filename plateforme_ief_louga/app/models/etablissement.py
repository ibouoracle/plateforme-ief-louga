#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modèle Établissement - Plateforme IEF Louga
Data Analyst International
"""

from app import db
from datetime import datetime

class Etablissement(db.Model):
    """Modèle pour les établissements scolaires"""
    
    __tablename__ = 'etablissements'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(200), nullable=False)
    type_etablissement = db.Column(db.String(50), nullable=False)  # ELEMENTAIRE, PRESCOLAIRE, etc.
    arrondissement = db.Column(db.String(100), nullable=False)
    commune = db.Column(db.String(100), nullable=False)
    district = db.Column(db.String(100))
    zone = db.Column(db.String(100))
    adresse = db.Column(db.Text)
    code_administratif = db.Column(db.String(50))
    
    # Géolocalisation
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    
    # Informations administratives
    statut = db.Column(db.String(50))
    type_statut = db.Column(db.String(50))
    cycle = db.Column(db.String(50))
    date_creation = db.Column(db.Date)
    date_ouverture = db.Column(db.Date)
    
    # Contacts
    directeur = db.Column(db.String(200))
    contact_1 = db.Column(db.String(50))
    contact_2 = db.Column(db.String(50))
    email_directeur = db.Column(db.String(200))
    email_etablissement = db.Column(db.String(200))
    telephone_fixe = db.Column(db.String(50))
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    personnel = db.relationship('Personnel', backref='etablissement_rel', lazy='dynamic')
    
    def __repr__(self):
        return f'<Etablissement {self.nom}>'
    
    def to_dict(self):
        """Convertir en dictionnaire pour API JSON"""
        return {
            'id': self.id,
            'nom': self.nom,
            'type_etablissement': self.type_etablissement,
            'arrondissement': self.arrondissement,
            'commune': self.commune,
            'district': self.district,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'directeur': self.directeur,
            'contact_1': self.contact_1,
            'email_directeur': self.email_directeur,
            'statut': self.statut
        }
    
    @staticmethod
    def get_statistics():
        """Statistiques des établissements"""
        stats = {}
        
        # Total par type
        types = db.session.query(
            Etablissement.type_etablissement,
            db.func.count(Etablissement.id)
        ).group_by(Etablissement.type_etablissement).all()
        
        stats['par_type'] = {type_etab: count for type_etab, count in types}
        
        # Total par arrondissement
        arrondissements = db.session.query(
            Etablissement.arrondissement,
            db.func.count(Etablissement.id)
        ).group_by(Etablissement.arrondissement).all()
        
        stats['par_arrondissement'] = {arr: count for arr, count in arrondissements}
        
        # Total général
        stats['total'] = Etablissement.query.count()
        
        # Taux de contact
        with_contact = Etablissement.query.filter(Etablissement.contact_1.isnot(None)).count()
        stats['taux_contact'] = (with_contact / stats['total'] * 100) if stats['total'] > 0 else 0
        
        return stats
