#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modèle Utilisateur - Plateforme IEF Louga
Data Analyst International
"""

from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User(UserMixin, db.Model):
    """Modèle pour les utilisateurs de la plateforme"""
    
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(200), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    
    # Informations personnelles
    prenom = db.Column(db.String(100))
    nom = db.Column(db.String(100))
    
    # Rôles et permissions
    role = db.Column(db.String(50), default='consultant')  # admin, gestionnaire, consultant
    is_active = db.Column(db.Boolean, default=True)
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    def set_password(self, password):
        """Hasher le mot de passe"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Vérifier le mot de passe"""
        return check_password_hash(self.password_hash, password)
    
    def has_permission(self, permission):
        """Vérifier les permissions selon le rôle"""
        permissions = {
            'admin': ['read', 'write', 'delete', 'manage_users'],
            'gestionnaire': ['read', 'write'],
            'consultant': ['read']
        }
        return permission in permissions.get(self.role, [])
    
    @property
    def nom_complet(self):
        """Nom complet de l'utilisateur"""
        if self.prenom and self.nom:
            return f"{self.prenom} {self.nom}"
        return self.username
    
    def __repr__(self):
        return f'<User {self.username}>'
