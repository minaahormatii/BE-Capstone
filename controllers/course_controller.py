from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth
from models.course import Courses, course_schema, courses_schema
from util.reflection import populate_object

@authenticate_return_auth
def add_course(auth_info):
    post_data = request.form if request.form else request.get_json()

    if auth_info.user.role.role_name == "super-admin":

        new_course = Courses.new_course_obj()
        populate_object(new_course, post_data)

        db.session.add(new_course)
        db.session.commit()

        return jsonify({"message": "course created", "result": course_schema.dump(new_course)}), 201

    return jsonify({"message": "invalid permisssion"}), 403

@authenticate_return_auth
def course_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        courses_query = db.session.query(Courses).all()
        
        return jsonify({"message": "courses found", "results": courses_schema.dump(courses_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def course_get_by_id(course_id, auth_info):
    course_query = db.session.query(Courses).filter(Courses.course_id == course_id).first()

    if not course_query:
        return jsonify({"message": "course not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":
    
        return jsonify({"message": "course found", "result": course_schema.dump(course_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def course_get_by_name(course_name, auth_info):
    course_query = db.session.query(Courses).filter(Courses.course_name == course_name).first()

    if not course_query:
        return jsonify({"message": "course not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":
    
        return jsonify({"message": "course found", "result": course_schema.dump(course_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def course_get_by_difficulty(difficulty_level, auth_info):
    course_query = db.session.query(Courses).filter(Courses.difficulty_level == difficulty_level).all()

    if not course_query:
        return jsonify({"message": "course not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":
        return jsonify({"message": "courses found", "results": courses_schema.dump(course_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def course_update_by_id(course_id, auth_info):
    course_query = db.session.query(Courses).filter(Courses.course_id == course_id).first()

    if not course_query:
        return jsonify({"message": "course not found"}), 404

    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.get_json()

        populate_object(course_query, post_data)
        db.session.commit()

        return jsonify({"message": "course updated", "result": course_schema.dump(course_query)}), 200

    return jsonify({"message": "invalid permisssion"}), 403

@authenticate_return_auth
def course_delete_by_id(course_id, auth_info):
    course_query = db.session.query(Courses).filter(Courses.course_id == course_id).first()

    if not course_query:
            return jsonify({"message": "course not found"}), 404

    if auth_info.user.role.role_name == "super-admin":
        
        try:
            db.session.delete(course_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify({"message": "unable to delete course"}), 400
        
        return jsonify({"message": "course deleted"}), 200

    return jsonify({"message": "invalid permisssion"}), 403