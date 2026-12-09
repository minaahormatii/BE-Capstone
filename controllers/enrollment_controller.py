from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth
from models.enrollment import Enrollments, enrollment_schema, enrollments_schema
from models.app_user import AppUsers
from models.program import Programs
from util.reflection import populate_object


@authenticate_return_auth
def add_enrollment(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json
        user_id = post_data.get("user_id")
        program_id = post_data.get("program_id")

        if not user_id or not program_id:
            return jsonify({"message": "user_id and program_id are required"}), 400

        user_query = db.session.query(AppUsers).filter(AppUsers.user_id == user_id).first()
        program_query = db.session.query(Programs).filter(Programs.program_id == program_id).first()

        if not user_query:
            return jsonify({"message": "user not found"}), 404

        if not program_query:
            return jsonify({"message": "program not found"}), 404

        if not user_query.active:
            return jsonify({"message": "user is inactive"}), 400

        existing_enrollment = db.session.query(Enrollments).filter(Enrollments.user_id == user_id, Enrollments.program_id == program_id).first()

        if existing_enrollment:
            return jsonify({"message": "user is already enrolled in this program"}), 409

        new_enrollment = Enrollments.new_enrollment_obj()

        populate_object(new_enrollment, post_data)


        db.session.add(new_enrollment)
        db.session.commit()

        return jsonify({"message": "enrollment created", "result": enrollment_schema.dump(new_enrollment)}), 201
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def enrollment_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        enrollments_query = db.session.query(Enrollments).all()
        
        return jsonify({"message": "enrollments found", "results": enrollments_schema.dump(enrollments_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def enrollment_get_by_id(enrollment_id, auth_info):

    enrollment_query = db.session.query(Enrollments).filter(Enrollments.enrollment_id == enrollment_id).first()

    if not enrollment_query:
        return jsonify({"message": "enrollment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "enrollment found", "result": enrollment_schema.dump(enrollment_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def enrollment_get_by_user_id(user_id, auth_info):
    enrollments_query = db.session.query(Enrollments).filter(Enrollments.user_id == user_id).all()

    if not enrollments_query:
        return jsonify({"message": "enrollment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "enrollments found", "results": enrollments_schema.dump(enrollments_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def enrollment_get_by_program_id(program_id, auth_info):
    enrollments_query = db.session.query(Enrollments).filter(Enrollments.program_id == program_id).all()

    if not enrollments_query:
        return jsonify({"message": "enrollment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "enrollments found", "results": enrollments_schema.dump(enrollments_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def enrollment_update_by_id(enrollment_id, auth_info):

    enrollment_query = db.session.query(Enrollments).filter(Enrollments.enrollment_id == enrollment_id).first()

    if not enrollment_query:
        return jsonify({"message": "enrollment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json

        populate_object(enrollment_query, post_data)

        db.session.commit()

        return jsonify({"message": "enrollment updated", "result": enrollment_schema.dump(enrollment_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def enrollment_delete_by_id(enrollment_id, auth_info):

    enrollment_query = db.session.query(Enrollments).filter(Enrollments.enrollment_id == enrollment_id).first()

    if not enrollment_query:
        return jsonify({"message": "enrollment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        try:
            db.session.delete(enrollment_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify ({"message": "unable to delete enrollment"}), 400

        return jsonify({"message": "enrollment deleted"}), 200


    return jsonify({"message": "invalid permissions"}), 403