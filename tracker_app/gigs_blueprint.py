from flask import Blueprint, request, jsonify, g, current_app, abort
from tracker_app.models import User, Gig
from tracker_app.extensions import db
from sqlalchemy.exc import IntegrityError

from .auth.decorators import require_auth

gigs_bp = Blueprint("gigs", __name__)

def gig_to_dict(row):
    return {
        "id": row.id,
        "title": row.title,
        "description": row.description,
        "rate": row.rate,
        "gig_type": row.gig_type,
        "status": row.status,
        "user_id": row.user_id
    }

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

@gigs_bp.get("/gigs")
@require_auth
def list_gigs():
    page_raw = request.args.get("page", "1")
    per_page_raw = request.args.get("per_page", "10")

    try:
        page = int(page_raw)
        per_page = int(per_page_raw)
    except ValueError:
        abort(400)
    if page < 1 or per_page < 1 or per_page > 25:
        abort(400)
    user = g.current_user
    user_id = user["id"]
    # gigs = Gig.query.filter(Gig.user_id == user_id).all()
    pagination = Gig.query \
        .filter(Gig.user_id == user_id) \
        .order_by(Gig.id) \
        .paginate(page=page, per_page=per_page, error_out=False)

    gigs = pagination.items
    total = pagination.total
    pages = pagination.pages

    items = [gig_to_dict(g) for g in gigs]

    response = {
        "data": {
            "items": items,
            "page": page,
            "per_page": per_page,
            "total": total,
            "pages": pages
        },
        "error": None
    }

    return jsonify(response), 200 

@gigs_bp.get("/gigs/<int:gig_id>")
@require_auth
def get_gig(gig_id):
    user = g.current_user
    gig = Gig.query.filter(Gig.id == gig_id).first()
    if not gig:
        return jsonify({
            "code": "NOT_FOUND",
            "message": "gig not found"
        }), 404
    if gig.user_id != user["id"]:
        return jsonify({
            "code": "FORBIDDEN",
            "message": "gig belongs to another user"
        }), 403
    return jsonify(gig_to_dict(gig)), 200

@gigs_bp.post("/gigs")
@require_auth
def create_gig():
    data = request.get_json()
    if not data or not all([data.get("title"), data.get("rate"), data.get("gig_type"), data.get("status")]):
        return jsonify({ 
            "code": "VALIDATION_ERROR",
            "message": "missing or invalid fields"
        }), 400
    user_id = g.current_user["id"]
    try:
        new_gig = Gig(
            title = data.get("title"),
            description = data.get("description"),
            rate = data.get("rate"),
            gig_type = data.get("gig_type"),
            status = data.get("status"),
            user_id = user_id
        )
        db.session.add(new_gig)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        # keep your existing response body / status code
        return jsonify({
            "code": "GIG_CONFLICT",
            "message": "a gig with that title already exists"
        }), 409
    return jsonify(gig_to_dict(new_gig)), 201

@gigs_bp.patch("/gigs/<int:gig_id>")
@require_auth
def update_gig(gig_id):
    user = g.current_user
    existing_gig = Gig.query.filter(Gig.id == gig_id).first()
    if existing_gig is None:
        return jsonify({
            "code": "NOT_FOUND",
            "message": "gig not found"
        }), 404
    if existing_gig.user_id != user["id"]:
        return jsonify({
            "code": "FORBIDDEN",
            "message": "gig belongs to another user"
        }), 403
    data = request.get_json()
    if "title" in data:
        existing_gig.title = data.get("title")
    if "description" in data:
        existing_gig.description = data.get("description")
    if "rate" in data:
        existing_gig.rate = data.get("rate")
    if "gig_type" in data:
        existing_gig.gig_type = data.get("gig_type")
    if "status" in data:
        existing_gig.status = data.get("status")

    db.session.commit()

    return jsonify(gig_to_dict(existing_gig)), 200


@gigs_bp.delete("/gigs/<int:gig_id>")
@require_auth
def delete_gig(gig_id):
    user = g.current_user
    existing_gig = Gig.query.filter(Gig.id == gig_id).first()
    if existing_gig is None:
        return jsonify({
            "code": "NOT_FOUND",
            "message": "gig not found"
        }), 404
    if existing_gig.user_id != user["id"]:
        return jsonify({
            "code": "FORBIDDEN",
            "message": "gig belongs to another user"
        }), 403
    db.session.delete(existing_gig)
    db.session.commit()
    return jsonify(""), 204


