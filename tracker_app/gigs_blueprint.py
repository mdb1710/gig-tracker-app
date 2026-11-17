from flask import Blueprint, request, jsonify, g, current_app

gigs_bp = Blueprint("gigs", __name__)

@gigs_bp.get("/")
def gigs_home():
    return "gigs is running"