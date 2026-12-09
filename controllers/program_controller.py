from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth
from models.program import Programs, program_schema, programs_schema
from models.course import Courses, course_schema
from models.organization import Organizations
from util.reflection import populate_object

@authenticate_return_auth
def add_program(auth_info):
    post_data = request.form if request.form else request.get_json()
    organization_id = post_data.get("organization_id")

    if not organization_id:
        return jsonify({"message": "organization_id is required."}), 400

    organization_query = db.session.query(Organizations).filter(Organizations.organization_id == organization_id).first()

    if not organization_query:
        return jsonify({"message": "organization not found"}), 404

    if auth_info.user.role.role_name == "super-admin":

        new_program = Programs.new_program_obj()
        populate_object(new_program, post_data)

        db.session.add(new_program)
        db.session.commit()

        return jsonify({"message": "program created", "result": program_schema.dump(new_program)}), 201

    return jsonify({"message": "invalid permisssion"}), 403

@authenticate_return_auth
def create_program_course(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.get_json()

        program_id = post_data.get("program_id")
        course_id = post_data.get("course_id")

        if not program_id or not course_id:
            return jsonify({"message": "program_id and course_id are required."}), 400

        program_query = db.session.query(Programs).filter(Programs.program_id == program_id).first()
        if not program_query:
            return jsonify({"message": "program not found"}), 404
        
        course_query = db.session.query(Courses).filter(Courses.course_id == course_id).first()
        if not course_query:
            return jsonify({"message": "course not found"}), 404

        if course_query in program_query.courses:
            return jsonify({"message": "course already exists in program"}), 400


        program_query.courses.append(course_query)
        db.session.commit()

        return jsonify({"message": "course added to program", "result": program_schema.dump(program_query)}), 200

    return jsonify({"message": "invalid permisssion"}), 403

@authenticate_return_auth
def program_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        programs_query = db.session.query(Programs).all()
        
        return jsonify({"message": "programs found", "results": programs_schema.dump(programs_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403


@authenticate_return_auth
def program_get_by_id(program_id, auth_info):
    if auth_info.user.role.role_name == "super-admin":
        program_query = db.session.query(Programs).filter(Programs.program_id == program_id).first()

        if not program_query:
            return jsonify({"message": "program not found"}), 404
    
        return jsonify({"message": "program found", "result": program_schema.dump(program_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def program_get_by_organization_id(organization_id, auth_info):
    if auth_info.user.role.role_name == "super-admin":
        programs_query = db.session.query(Programs).filter(Programs.organization_id == organization_id).all()

        if not programs_query:
            return jsonify({"message": "programs not found"}), 404
        
        return jsonify({"message": "programs found", "results": programs_schema.dump(programs_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def program_get_by_name(program_name, auth_info):
    if auth_info.user.role.role_name == "super-admin":
        program_query = db.session.query(Programs).filter(Programs.program_name == program_name).first()

        if not program_query:
            return jsonify({"message": "program not found"}), 404
        
        return jsonify({"message": "program found", "result": program_schema.dump(program_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def program_update_by_id(program_id, auth_info):
    program_query = db.session.query(Programs).filter(Programs.program_id == program_id).first()

    if not program_query:
        return jsonify({"message": "program not found"}), 404

    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.get_json()

        if program_query:
            populate_object(program_query, post_data)

            db.session.commit()

            return jsonify({"message": "program updated", "result": program_schema.dump(program_query)}), 200

    return jsonify({"message": "invalid permisssion"}), 403

@authenticate_return_auth
def program_delete_by_id(program_id, auth_info):
    program_query = db.session.query(Programs).filter(Programs.program_id == program_id).first()

    if not program_query:
            return jsonify({"message": "program not found"}), 404

    if auth_info.user.role.role_name == "super-admin":
        
        try:
            db.session.delete(program_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify({"message": "unable to delete program"}), 400
        
        return jsonify({"message": "program deleted"}), 200

    return jsonify({"message": "invalid permisssion"}), 403