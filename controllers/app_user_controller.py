from flask import jsonify, request
from flask_bcrypt import generate_password_hash

from db import db
from lib.authenticate import authenticate_return_auth
from models.app_user import AppUsers, user_schema, users_schema
from models.role import Roles
from models.organization import Organizations
from util.reflection import populate_object


def add_user():
    post_data = request.form if request.form else request.json
    organization_id = post_data.get("organization_id")
    role_id = post_data.get("role_id")

    if not organization_id or not role_id:
        return jsonify({"message": "organization_id and role_id are required"}), 400

    organization_query = db.session.query(Organizations).filter(Organizations.organization_id == organization_id).first()
    role_query = db.session.query(Roles).filter(Roles.role_id == role_id).first()

    if not organization_query:
        return jsonify({"message": "organization not found"}), 404

    if not role_query:
        return jsonify({"message": "role not found"}), 404

    existing_user = db.session.query(AppUsers).filter(AppUsers.email == post_data.get("email")).first()

    if existing_user:
        return jsonify({"message": "user email already exists"}), 409

    new_user = AppUsers.new_user_obj()

    populate_object(new_user, post_data)

    new_user.password = generate_password_hash(new_user.password).decode("utf8")

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "user created", "result": user_schema.dump(new_user)}), 201

@authenticate_return_auth
def user_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        users_query = db.session.query(AppUsers).all()
        
        return jsonify({"message": "users found", "results": users_schema.dump(users_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def user_get_by_id(user_id, auth_info):

    user_query = db.session.query(AppUsers).filter(AppUsers.user_id == user_id).first()

    if not user_query:
        return jsonify({"message": "user not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin" or str(auth_info.user.user_id) == user_id:

        return jsonify({"message": "user found", "result": user_schema.dump(user_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def user_get_by_organization_id(organization_id, auth_info):
    if auth_info.user.role.role_name == "super-admin":
    
        users_query = db.session.query(AppUsers).filter(AppUsers.organization_id == organization_id).all()

        if not users_query:
            return jsonify({"message": "users not found"}), 404
        
        return jsonify({"message": "users found", "results": users_schema.dump(users_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def user_get_by_email(email, auth_info):
    if auth_info.user.role.role_name == "super-admin":
    
        user_query = db.session.query(AppUsers).filter(AppUsers.email == email).first()

        if not user_query:
            return jsonify({"message": "user not found"}), 404
        
        return jsonify({"message": "user found", "result": user_schema.dump(user_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def user_get_by_role_id(role_id, auth_info):
    if auth_info.user.role.role_name == "super-admin":
    
        users_query = db.session.query(AppUsers).filter(AppUsers.role_id == role_id).all()

        if not users_query:
            return jsonify({"message": "users not found"}), 404
        
        return jsonify({"message": "users found", "results": users_schema.dump(users_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def user_get_active(active, auth_info):
    active = active.lower() == "true"
    if auth_info.user.role.role_name == "super-admin":
    
        users_query = db.session.query(AppUsers).filter(AppUsers.active == active).all()

        if not users_query:
            return jsonify({"message": "users not found"}), 404
        
        return jsonify({"message": "users found", "results": users_schema.dump(users_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def user_update_by_id(user_id, auth_info):

    user_query = db.session.query(AppUsers).filter(AppUsers.user_id == user_id).first()

    if not user_query:
        return jsonify({"message": "user not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin" or str(auth_info.user.user_id) == user_id:

        post_data = request.form if request.form else request.json

        populate_object(user_query, post_data)

        db.session.commit()

        return jsonify({"message": "user updated", "result": user_schema.dump(user_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def user_delete_by_id(user_id, auth_info):

    user_query = db.session.query(AppUsers).filter(AppUsers.user_id == user_id).first()

    if not user_query:
        return jsonify({"message": "user not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        try:
            db.session.delete(user_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify ({"message": "unable to delete user"}), 400

        return jsonify({"message": "user deleted"}), 200


    return jsonify({"message": "invalid permissions"}), 403