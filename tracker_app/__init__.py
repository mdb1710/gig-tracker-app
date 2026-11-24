from flask import Flask
from .extensions import db, migrate
from .config import DevelopmentConfig, TestingConfig, ProductionConfig

from dotenv import load_dotenv

from tracker_app.health import health_bp
from .auth_blueprint import auth_bp
from .gigs_blueprint import gigs_bp


load_dotenv()

def create_app(config_name='development'):
    app = Flask(__name__)

    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig
    }
    config_class = config_map[config_name]
    app.config.from_object(config_class)
    print("Current TTL", app.config["JWT_ACCESS_TTL_MINUTES"])
    from .models import User
    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(gigs_bp)

    return app