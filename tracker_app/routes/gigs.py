from flask import Blueprint, request, jsonify, g, current_app

from tracker_app.models import User, Gig
from tracker_app.extensions import db

from sqlalchemy.exc import IntegrityError

from tracker_app.gigs_blueprint import gigs_bp

from auth.decorators import require_auth

def gig_to_dict(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "description": row["description"],
        "rate": row["rate"],
        "gig_type": bool(row["gig_type"]),
        "status": row["status"],
        "user_id": row["user_id"]
    }

@gigs_bp.route("/test")
@require_auth
def test_gigs():
    user = g.current_user
    return jsonify({ "success": "logged-in" }), 200

# @gigs_bp.post("/gigs")
# @require_auth
# def create_gig():
#     data = request.get_json()
#     if not data or not all([data.get("title"), data.get("rate"), data.get("gig_type"), data.get("status")]):
#         return jsonify({ 
#             "code": "DATA_ERROR",
#             "message": "missing or invalid fields"
#         }), 400
#     user_id = g.current_user["id"]
#     try:
#         new_gig = Gig(
#             title = data["title"],
#             description = data["description"],
#             rate = data["rate"],
#             gig_type = data["gig_type"],
#             status = data["status"],
#             user_id = user_id
#         )
#         db.session.add(new_gig)
#         db.session.commit()
#     except IntegrityError:
#         db.session.rollback()
#         # keep your existing response body / status code
#         return jsonify({
#             "error": "a gig with that title already exists"
#         }), 409
#     return jsonify(gig_to_dict(new_gig)), 201
        
    

