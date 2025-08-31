#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modèle Personnel - Plateforme IEF Louga
Data Analyst International
"""

from app import db
from datetime import datetime, date

class Personnel(db.Model):
    """Modèle pour le personnel éducatif"""
    
    __tablename__ = 'personnel'
    
    id = db.Column(db.Integer, primary_key=True)
    matricule = db.Column(db.String(50), unique=True)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    
    # Informations personnelles
    date_naissance = db.Column(db.Date)
    lieu_naissance = db.Column(db.String(200))
    genre = db.Column(db.String(10))  # M, F
    numero_cni = db.Column(db.String(50))
    
    # Informations professionnelles
    corps = db.Column(db.String(100))
    grade = db.Column(db.String(100))
    fonction = db.Column(db.String(100))
    specialite = db.Column(db.String(100))
    lieu_service = db.Column(db.String(200))
    commune_service = db.Column(db.String(100))
    district_service = db.Column(db.String(100))
    
    # Diplômes et formation
    diplome_academique = db.Column(db.String(200))
    diplome_professionnel = db.Column(db.String(200))
    date_entree_enseignement = db.Column(db.Date)
    arrivee_poste = db.Column(db.Date)
    
    # Situation familiale
    situation_matrimoniale = db.Column(db.String(50))
    nombre_enfants = db.Column(db.Integer, default=0)
    
    # Contacts
    contact = db.Column(db.String(50))
    email = db.Column(db.String(200))
    
    # Relations
    etablissement_id = db.Column(db.Integer, db.ForeignKey('etablissements.id'))
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Personnel {self.prenom} {self.nom}>'
    
    @property
    def age(self):
        """Calculer l'âge du personnel"""
        if self.date_naissance:
            today = date.today()
            return today.year - self.date_naissance.year - ((today.month, today.day) < (self.date_naissance.month, self.date_naissance.day))
        return None
    
    @property
    def nom_complet(self):
        """Nom complet du personnel"""
        return f"{self.prenom} {self.nom}"
    
    def to_dict(self):
        """Convertir en dictionnaire pour API JSON"""
        return {
            'id': self.id,
            'matricule': self.matricule,
            'nom_complet': self.nom_complet,
            'genre': self.genre,
            'age': self.age,
            'fonction': self.fonction,
            'specialite': self.specialite,
            'lieu_service': self.lieu_service,
            'commune_service': self.commune_service,
            'contact': self.contact,
            'etablissement_id': self.etablissement_id
        }
    
    @staticmethod
    def get_statistics():
        """Statistiques du personnel"""
        stats = {}
        
        # Total général
        stats['total'] = Personnel.query.count()
        
        # Répartition par genre
        genres = db.session.query(
            Personnel.genre,
            db.func.count(Personnel.id)
        ).group_by(Personnel.genre).all()
        
        stats['par_genre'] = {genre: count for genre, count in genres if genre}
        
        # Répartition par fonction
        fonctions = db.session.query(
            Personnel.fonction,
            db.func.count(Personnel.id)
        ).group_by(Personnel.fonction).all()
        
        stats['par_fonction'] = dict(fonctions[:10])  # Top 10
        
        # Âge moyen
        personnel_avec_age = Personnel.query.filter(Personnel.date_naissance.isnot(None)).all()
        if personnel_avec_age:
            ages = [p.age for p in personnel_avec_age if p.age]
            stats['age_moyen'] = sum(ages) / len(ages) if ages else 0
        else:
            stats['age_moyen'] = 0
        
        # Répartition par tranche d'âge
        stats['tranches_age'] = {
            '<30': len([p for p in personnel_avec_age if p.age and p.age < 30]),
            '30-40': len([p for p in personnel_avec_age if p.age and 30 <= p.age < 40]),
            '40-50': len([p for p in personnel_avec_age if p.age and 40 <= p.age < 50]),
            '50-60': len([p for p in personnel_avec_age if p.age and 50 <= p.age < 60]),
            '>60': len([p for p in personnel_avec_age if p.age and p.age >= 60])
        }
        
        return stats
