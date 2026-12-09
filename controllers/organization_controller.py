from flask import jsonify, request

from db import db
from lib.authenticate import authenticate, authenticate_return_auth
from models.organization import Organizations, organization_schema, organizations_schema
from util.reflection import populate_object


@authenticate_return_auth
def add_organization(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.get_json()

        existing_organization = db.session.query(Organizations).filter(Organizations.organization_name == post_data.get("organization_name")).first()

        if existing_organization:
            return jsonify({"message": "organization name already exists"}), 409

        existing_organization_email = db.session.query(Organizations).filter(Organizations.email == post_data.get("email")).first()

        if existing_organization_email:
            return jsonify({"message": "organization email already exists"}), 409

        new_organization = Organizations.new_org_obj()

        populate_object(new_organization, post_data)

        
        db.session.add(new_organization)
        db.session.commit()


        return jsonify({"message": "organization created", "result": organization_schema.dump(new_organization)}), 201

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def organization_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":
        organizations_query = db.session.query(Organizations).all()

        return jsonify({"message": "organizations found", "results": organizations_schema.dump(organizations_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def organization_get_by_id(organization_id, auth_info):

    organization_query = db.session.query(Organizations).filter(Organizations.organization_id == organization_id).first()

    if not organization_query:
        return jsonify({"message": "organization not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "organization found", "result": organization_schema.dump(organization_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def organization_get_by_name(organization_name, auth_info):

    organization_query = db.session.query(Organizations).filter(Organizations.organization_name == organization_name).first()

    if not organization_query:
        return jsonify({"message": "organization not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "organization found", "result": organization_schema.dump(organization_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def organization_get_by_email(email, auth_info):

    organization_query = db.session.query(Organizations).filter(Organizations.email == email).first()

    if not organization_query:
        return jsonify({"message": "organization not found"}), 404

    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "organization found", "result": organization_schema.dump(organization_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def organization_update_by_id(organization_id, auth_info):

    organization_query = db.session.query(Organizations).filter(Organizations.organization_id == organization_id).first()

    if not organization_query:
        return jsonify({"message": "organization not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json

        populate_object(organization_query, post_data)

        db.session.commit()

        return jsonify({"message": "organization updated", "result": organization_schema.dump(organization_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def organization_delete_by_id(organization_id, auth_info):

    organization_query = db.session.query(Organizations).filter(Organizations.organization_id == organization_id).first()

    if not organization_query:
        return jsonify({"message": "organization not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        try:
            db.session.delete(organization_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify ({"message": "unable to delete organization"}), 400

        return jsonify({"message": "organization deleted"}), 200


    return jsonify({"message": "invalid permissions"}), 403
    