from flask import Flask
from .extensions import db, migrate
from .config import DevelopmentConfig, TestingConfig, ProductionConfig

from dotenv import load_dotenv

from tracker_app.health import health_bp
from .auth_blueprint import auth_bp


load_dotenv()

def create_app(config_name='development'):
    from .gigs_blueprint import gigs_bp
    app = Flask(__name__)

    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig
    }
    config_class = config_map[config_name]
    app.config.from_object(config_class)
    print("DB URI:", app.config["SQLALCHEMY_DATABASE_URI"])
    from .models import User
    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(gigs_bp, url_prefix="/gigs")
    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)

    return app