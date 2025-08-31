#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Formulaires d'authentification - Plateforme IEF Louga
Data Analyst International
"""

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length

class LoginForm(FlaskForm):
    """Formulaire de connexion"""
    username = StringField(
        'Nom d\'utilisateur', 
        validators=[DataRequired(message='Le nom d\'utilisateur est requis')]
    )
    password = PasswordField(
        'Mot de passe', 
        validators=[DataRequired(message='Le mot de passe est requis')]
    )
    remember_me = BooleanField('Se souvenir de moi')
    submit = SubmitField('Se connecter')
