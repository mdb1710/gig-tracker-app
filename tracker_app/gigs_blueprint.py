from flask import Blueprint, request, jsonify, g, current_app

from .auth.decorators import require_auth

gigs_bp = Blueprint("gigs", __name__)

@gigs_bp.get("/home")
@require_auth
def gigs_home():
    return "gigs is running"