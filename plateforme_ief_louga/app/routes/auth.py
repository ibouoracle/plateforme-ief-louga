#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Routes Authentification - Plateforme IEF Louga
Data Analyst International
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.models.user import User
from app.forms.auth import LoginForm
from app import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Page de connexion"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    form = LoginForm()
    
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password) and user.is_active:
            login_user(user, remember=form.remember_me.data)
            from datetime import datetime
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            return redirect(url_for('main.dashboard'))
        else:
            flash('Nom d\'utilisateur ou mot de passe incorrect', 'error')
    
    return render_template('auth/login.html', form=form)

@auth_bp.route('/logout')
@login_required
def logout():
    """Déconnexion"""
    logout_user()
    flash('Vous avez été déconnecté avec succès', 'info')
    return redirect(url_for('auth.login'))

@auth_bp.route('/profile')
@login_required
def profile():
    """Profil utilisateur"""
    return render_template('auth/profile.html')

# Route pour créer un utilisateur admin par défaut
@auth_bp.route('/create-admin')
def create_admin():
    """Créer un utilisateur admin par défaut (à supprimer en production)"""
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@ief-louga.sn',
            role='admin',
            prenom='Administrateur',
            nom='Système'
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        # Créer aussi un gestionnaire
        gestionnaire = User(
            username='gestionnaire',
            email='gestionnaire@ief-louga.sn',
            role='gestionnaire',
            prenom='Gestionnaire',
            nom='IEF'
        )
        gestionnaire.set_password('gest123')
        db.session.add(gestionnaire)
        
        # Créer un consultant
        consultant = User(
            username='consultant',
            email='consultant@ief-louga.sn',
            role='consultant',
            prenom='Consultant',
            nom='Données'
        )
        consultant.set_password('consul123')
        db.session.add(consultant)
        
        db.session.commit()
        return 'Utilisateurs créés: admin/admin123, gestionnaire/gest123, consultant/consul123'
    return 'Utilisateurs déjà existants'
