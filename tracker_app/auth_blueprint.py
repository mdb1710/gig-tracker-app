from flask import Blueprint, request, jsonify, g, current_app

from .models import User
from .extensions import db
from werkzeug.security import generate_password_hash, check_password_hash

import jwt
import os
from datetime import datetime, timedelta

from .auth.decorators import require_auth

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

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

@auth_bp.post("/login")
def user_login():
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
        }), 401

    user = User.query.filter_by(username=username).first()

    if user is None:
        return jsonify({
            "code": "INVALID CREDENTIALS",
            "message": "Invalid username or password"
        }), 401

    secret = current_app.config["JWT_SECRET_KEY"]
    alg = current_app.config["JWT_ALGORITHM"]
    ttl_minutes = current_app.config["JWT_ACCESS_TTL_MINUTES"]
    exp = datetime.utcnow() + timedelta(minutes=ttl_minutes)

    stored_hash = user.password_hash

    if not check_password_hash(stored_hash, password):
        return jsonify({
            "code": "INVALID CREDENTIALS",
            "message": "Invalid username or password"
        }), 401

    payload = {
            "sub": str(user.id),
            "username": user.username,
            "role": user.role,
            "exp": exp
        }

    token = jwt.encode(payload, secret, algorithm=alg)

    return jsonify({
        "username": user.username,
        "role": user.role,
        "token": token
    }), 200

@auth_bp.get("/me")
@require_auth
def me():
    user = g.current_user
    print(user)
    response_body = {
        "username": user["username"],
        "role": user["role"]
    }
    return jsonify(response_body), 200

@auth_bp.put("/me")
@require_auth
def update_username():
    data = request.get_json()
    user = g.current_user
    id = user["id"]
    new_username = data.get("username")
    updated_user = User.query.get(id)
    if updated_user is None:
        return jsonify({ "code": "INVALID CREDENTIALS", "message": "user not found"}), 404
    updated_user.username = new_username
    db.session.add(updated_user)
    db.session.commit()

    response_body = {
        "username": new_username,
        "user": user["role"]
    }

    return jsonify(response_body), 200 