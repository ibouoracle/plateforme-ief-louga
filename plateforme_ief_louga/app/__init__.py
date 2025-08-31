# Plateforme IEF Louga
# Système de Gestion Éducative - Version 1.0
# Data Analyst International

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os

# Initialisation des extensions
db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    """Factory pattern pour créer l'application Flask"""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = 'ief-louga-secret-key-2025'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ief_louga.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialisation des extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Veuillez vous connecter pour accéder à cette page.'
    login_manager.login_message_category = 'info'
    
    # Import des modèles
    from app.models import etablissement, personnel, user
    
    # Enregistrement des blueprints
    from app.routes.main import main_bp
    from app.routes.etablissements import etablissements_bp
    from app.routes.personnel import personnel_bp
    from app.routes.rapports import rapports_bp
    from app.routes.auth import auth_bp
    from app.routes.api import api_bp
    from app.routes.admin import admin_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(etablissements_bp, url_prefix='/etablissements')
    app.register_blueprint(personnel_bp, url_prefix='/personnel')
    app.register_blueprint(rapports_bp, url_prefix='/rapports')
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    @login_manager.user_loader
    def load_user(user_id):
        from app.models.user import User
        return User.query.get(int(user_id))
    
    # Création des tables si elles n'existent pas
    with app.app_context():
        db.create_all()
        
        # Créer l'utilisateur admin par défaut s'il n'existe pas
        from app.models.user import User
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin_user = User(
                username='admin',
                email='admin@ief-louga.sn',
                role='admin'
            )
            admin_user.set_password('admin123')
            db.session.add(admin_user)
            db.session.commit()
            print("👤 Utilisateur administrateur créé automatiquement:")
            print("   - Username: admin")
            print("   - Password: admin123")
        else:
            print("👤 Utilisateur administrateur existe déjà dans la base de données")
    
    return app
