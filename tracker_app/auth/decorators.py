import os, jwt
from flask import request, jsonify, g
from functools import wraps
from jwt import InvalidTokenError, ExpiredSignatureError 

JWT_SECRET_KEY = os.environ["JWT_SECRET_KEY"]

def require_auth(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        token = None
        user_id = None

        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "missing or invalid Authorization header"}), 401
    
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ", 1)[1].strip()
    
        try:
            claims = jwt.decode(token, JWT_SECRET_KEY, algorithms=["HS256"])
            user_id = int(claims["sub"])
        except ExpiredSignatureError:
            return jsonify({"error": "token expired, please log in again"}), 401
        except InvalidTokenError as e:
            print("JWT DECODE ERROR:", repr(e))
            return jsonify({"error": "invalid token"}), 401

        g.current_user = {
            "id": user_id,
            "username": claims.get("username"),
            "role": claims.get("role"),
            "token": token,    
        }

        return f(*args, **kwargs)

    return wrapper