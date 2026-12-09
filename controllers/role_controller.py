from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth
from models.role import Roles, role_schema, roles_schema
from util.reflection import populate_object


@authenticate_return_auth
def add_role(auth_info):
    if auth_info.user.role.role_name == "super-admin":
        post_data = request.form if request.form else request.get_json()

        new_role = Roles.new_role_obj()
        populate_object(new_role, post_data)

        db.session.add(new_role)
        db.session.commit()

        return jsonify({"message": "role created", "result": role_schema.dump(new_role)}), 201

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def role_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":
        roles_query = db.session.query(Roles).all()

        return jsonify({"message": "roles found", "results": roles_schema.dump(roles_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def role_get_by_id(role_id, auth_info):

    role_query = db.session.query(Roles).filter(Roles.role_id == role_id).first()

    if not role_query:
        return jsonify({"message": "role not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "role found", "result": role_schema.dump(role_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def role_get_by_name(role_name, auth_info):

    role_query = db.session.query(Roles).filter(Roles.role_name == role_name).first()

    if not role_query:
        return jsonify({"message": "role not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "role found", "result": role_schema.dump(role_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def role_update_by_id(role_id, auth_info):

    role_query = db.session.query(Roles).filter(Roles.role_id == role_id).first()

    if not role_query:
        return jsonify({"message": "role not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json

        populate_object(role_query, post_data)

        db.session.commit()

        return jsonify({"message": "role updated", "result": role_schema.dump(role_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def role_delete_by_id(role_id, auth_info):

    role_query = db.session.query(Roles).filter(Roles.role_id == role_id).first()

    if not role_query:
        return jsonify({"message": "role not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        try:
            db.session.delete(role_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify ({"message": "unable to delete role"}), 400

        return jsonify({"message": "role deleted"}), 200


    return jsonify({"message": "invalid permissions"}), 403
    