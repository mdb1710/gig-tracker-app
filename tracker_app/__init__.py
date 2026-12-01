from flask import Flask, jsonify
from .extensions import db, migrate
from .config import DevelopmentConfig, TestingConfig, ProductionConfig

from dotenv import load_dotenv

from tracker_app.health import health_bp
from .auth_blueprint import auth_bp
from .gigs_blueprint import gigs_bp


load_dotenv()

def create_app(config_name='development'):
    app = Flask(__name__)

    @app.errorhandler(400)
    def handle_400(err):
        response = {
            "code": "VALIDATION_ERROR",
            "message": "Request is invalid or malformed",
        }
        return jsonify(response), 400

    @app.errorhandler(401)
    def handle_401(err):
        response = {
            "code": "UNAUTHORIZED",
            "message": "Authentication required or invalid credentials"
        }
        return jsonify(response), 401

    @app.errorhandler(403)
    def handle_403(err):
        response = {
            "code": "FORBIDDEN",
            "message": "You do not have permission to perform this action"
        }
        return jsonify(response), 403

    @app.errorhandler(404)
    def handle_404(err):
        response = {
            "code": "NOT_FOUND",
            "message": "resource not found"
        }
        return jsonify(response), 404

    @app.errorhandler(405)
    def handle_405(err):
        response = {
            "code": "METHOD_NOT_ALLOWED",
            "message": "resource is using a method that isn't allowed"
        }
        return jsonify(response), 405

    @app.errorhandler(500)
    def handle_500(err):
        response = {
            "code": "INTERNAL_SERVER_ERROR",
            "message": "server is unable to fulfill the request"
        }
        return jsonify(response), 500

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