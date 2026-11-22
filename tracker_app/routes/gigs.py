from flask import Blueprint, request, jsonify, g, current_app

gigs_bp = Blueprint("gigs", __name__ )

from auth.decorators import require_auth

@gigs_bp.route("/test")
@require_auth
def test_gigs():
    user = g.current_user
    return jsonify({ "success": "logged-in" }), 200