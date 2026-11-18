from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)

@health_bp.get("/health")
def get_health():
    return jsonify({ "health": "ok"}), 200