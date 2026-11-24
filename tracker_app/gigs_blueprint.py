from flask import Blueprint, request, jsonify, g, current_app

from .auth.decorators import require_auth

gigs_bp = Blueprint("gigs", __name__)

@gigs_bp.get("/home")
@require_auth
def gigs_home():
    return "gigs is running"

@gigs_bp.get("/admin/gigs")
@require_auth
def check_admin():
    user = g.current_user
    print("USER IS", user)
    print(user["role"])
    if user["role"] != "admin":
        return jsonify({ 
            "code": "FORBIDDEN", 
            "message": "admins only"
        }), 403
    return jsonify({ "role": "admin"}), 200