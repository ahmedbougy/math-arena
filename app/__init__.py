from flask import Flask
from .extensions import db, login_manager, migrate
from config import DevelopmentConfig, ProductionConfig

from .blueprints.auth import auth_bp
from .blueprints.auth import routes 
from .blueprints.main import main_bp
from .blueprints.main import routes
from .blueprints.game import game_bp
from .blueprints.game import routes
from .blueprints.leaderboard import leaderboard_bp
from .blueprints.leaderboard import routes

from .models import User, Question
from . import models
from .commands import seed_db
import os

def create_app(config_class=None):
    if config_class is None:
        if os.getenv('DATABASE_URL'):
            config_class = ProductionConfig
        else:
            config_class = DevelopmentConfig

    app = Flask(__name__)
    
    # 1. الإعدادات
    app.config.from_object(config_class)
    # اعداد الرابط
    @property
    def SQLALCHEMY_DATABASE_URI(self):
        uri = os.getenv('DATABASE_URL')
        if uri and (uri.startswith("postgres://") or uri.startswith("postgresql://")):
            uri = uri.replace("postgres://", "postgresql+psycopg://", 1).replace("postgresql://", "postgresql+psycopg://", 1)
        return uri

    
    # 2. تهيئة الإضافات
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    
    # 3. user_loader
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, user_id)
    
    # 4. Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(game_bp)
    app.register_blueprint(leaderboard_bp)
    
    # 5.
    app.cli.add_command(seed_db)
    
    return app