from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
migrate = Migrate()
db = SQLAlchemy()
login_manager = LoginManager()
