from datetime import datetime, timedelta, timezone
import secrets

from flask import request, jsonify
from flask_bcrypt import check_password_hash

from db import db
from models.app_user import AppUsers
from models.auth_token import AuthTokens, auth_token_schema


def auth_token_add():
    post_data = request.form if request.form else request.json
    email = post_data.get("email")
    password = post_data.get("password")

    if not email or not password:
        return jsonify({"message": "invalid login"}), 401

    user_query = db.session.query(AppUsers).filter(AppUsers.email == email).first()

    if not user_query:
        return jsonify({"message": "invalid login"}), 401

    if not user_query.active:
        return jsonify({"message": "invalid login, user is not active"}), 403

    if not check_password_hash(user_query.password, password):
        return jsonify({"message": "invalid login"}), 401
    
    now_datetime = datetime.now(timezone.utc)
    expiration_datetime = now_datetime + timedelta(hours=12)

    existing_tokens = db.session.query(AuthTokens).filter(AuthTokens.user_id == user_query.user_id).all()

    for token in existing_tokens:
        if token.expiration < now_datetime:
            db.session.delete(token)

    new_token = AuthTokens(user_id=user_query.user_id, token=secrets.token_urlsafe(32), expiration=expiration_datetime)


    db.session.add(new_token)
    db.session.commit()

    return jsonify({"message": "auth success", "auth_info": auth_token_schema.dump(new_token)}), 201