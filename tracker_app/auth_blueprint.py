from flask import Blueprint, request, jsonify, g, current_app

from .models import User
from .extensions import db
from werkzeug.security import generate_password_hash, check_password_hash  

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/register")
def register_user():
    data = request.get_json()

    if data is None:
        return jsonify({
            "code": "VALIDATION_ERROR",
            "message": "Username and password are required"
        }), 400
    
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({
            "code": "VALIDATION_ERROR",
            "message": "Username and password are required"
        }), 400

    if len(username) > 50 or len(username) < 3:
        return jsonify({
            "code": "VALIDATION_ERROR",
            "message": "Username must have a min length of 3 and max length of 50"
        }), 400

    if len(password) > 100 or len(password) < 8:
        return jsonify({
            "code": "VALIDATION_ERROR",
            "message": "Password must have a min length of 8 and max length of 100"
        }), 400

    existing_user = User.query.filter_by(username=username).first()

    if existing_user is not None:
        return jsonify({
            "code": "USERNAME_TAKEN",
            "message": "Username is already in use"
        }), 409

    hashed_password = generate_password_hash(password)

    new_user = User(
        username = username,
        password_hash = hashed_password
    )

    db.session.add(new_user)
    db.session.commit()


    return jsonify({ 
        "id": new_user.id,
        "username": new_user.username
        }), 201