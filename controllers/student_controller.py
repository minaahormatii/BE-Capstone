from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth
from models.student import Students, student_schema, students_schema
from models.app_user import AppUsers
from util.reflection import populate_object


@authenticate_return_auth
def add_student(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json
        user_id = post_data.get("user_id")

        if not user_id:
            return jsonify({"message": "user_id is required"}), 400

        user_query = db.session.query(AppUsers).filter(AppUsers.user_id == user_id).first()

        if not user_query:
            return jsonify({"message": "user not found"}), 404

        existing_student = db.session.query(Students).filter(Students.user_id == user_id).first()

        if existing_student:
            return jsonify({"message": "student profile already exists"}), 409

        new_student = Students.new_student_obj()

        populate_object(new_student, post_data)

        db.session.add(new_student)
        db.session.commit()

        return jsonify({"message": "student created", "result": student_schema.dump(new_student)}), 201
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def student_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        students_query = db.session.query(Students).all()
        
        return jsonify({"message": "students found", "results": students_schema.dump(students_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def student_get_by_id(student_id, auth_info):

    student_query = db.session.query(Students).filter(Students.student_id == student_id).first()

    if not student_query:
        return jsonify({"message": "student not found"}), 404

    if auth_info.user.role.role_name == "super-admin":
        return jsonify({"message": "student found", "result": student_schema.dump(student_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def student_get_by_user_id(user_id, auth_info):
    if auth_info.user.role.role_name == "super-admin":

        student_query = db.session.query(Students).filter(Students.user_id == user_id).first()

        if not student_query:
            return jsonify({"message": "student not found"}), 404

        return jsonify({"message": "student found", "result": student_schema.dump(student_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def student_update_by_id(student_id, auth_info):

    student_query = db.session.query(Students).filter(Students.student_id == student_id).first()

    if not student_query:
        return jsonify({"message": "student not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin" or auth_info.user.user_id == student_query.user_id:

        post_data = request.form if request.form else request.json

        populate_object(student_query, post_data)

        db.session.commit()

        return jsonify({"message": "student updated", "result": student_schema.dump(student_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def student_delete_by_id(student_id, auth_info):

    student_query = db.session.query(Students).filter(Students.student_id == student_id).first()

    if not student_query:
        return jsonify({"message": "student not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        try: 
            db.session.delete(student_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify({"message": "unable to delete student"}), 400

        return jsonify({"message": "student deleted"}), 200
    
    return jsonify({"message": "invalid permissions"}), 403