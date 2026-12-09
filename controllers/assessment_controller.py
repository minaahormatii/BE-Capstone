from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth
from models.assessment import Assessments, assessment_schema, assessments_schema
from models.course import Courses
from util.reflection import populate_object


@authenticate_return_auth
def add_assessment(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json
        course_id = post_data.get("course_id")

        if not course_id:
            return jsonify({"message": "course_id is required"}), 400

        course_query = db.session.query(Courses).filter(Courses.course_id == course_id).first()

        if not course_query:
            return jsonify({"message": "course not found"}), 404

        existing_assessment = db.session.query(Assessments).filter(Assessments.title == post_data.get("title")).first()

        if existing_assessment:
            return jsonify({"message": "assessment title already exists"}), 409

        new_assessment = Assessments.new_assessment_obj()

        populate_object(new_assessment, post_data)


        db.session.add(new_assessment)
        db.session.commit()

        return jsonify({"message": "assessment created", "result": assessment_schema.dump(new_assessment)}), 201

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def assessment_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        assessments_query = db.session.query(Assessments).all()
        
        return jsonify({"message": "assessments found", "results": assessments_schema.dump(assessments_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def assessment_get_by_id(assessment_id, auth_info):

    assessment_query = db.session.query(Assessments).filter(Assessments.assessment_id == assessment_id).first()

    if not assessment_query:
        return jsonify({"message": "assessment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "assessment found", "result": assessment_schema.dump(assessment_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def assessment_get_by_course_id(course_id, auth_info):

    assessments_query = db.session.query(Assessments).filter(Assessments.course_id == course_id).all()

    if not assessments_query:
        return jsonify({"message": "assessments not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "assessments found", "results": assessments_schema.dump(assessments_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def assessment_get_by_title(title, auth_info):
    if auth_info.user.role.role_name == "super-admin":
        assessment_query = db.session.query(Assessments).filter(Assessments.title == title).first()

        if not assessment_query:
            return jsonify({"message": "assessment not found"}), 404
        
        return jsonify({"message": "assessment found", "result": assessment_schema.dump(assessment_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def assessment_update_by_id(assessment_id, auth_info):

    assessment_query = db.session.query(Assessments).filter(Assessments.assessment_id == assessment_id).first()

    if not assessment_query:
        return jsonify({"message": "assessment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json

        populate_object(assessment_query, post_data)

        db.session.commit()

        return jsonify({"message": "assessment updated", "result": assessment_schema.dump(assessment_query)}), 200


    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def assessment_delete_by_id(assessment_id, auth_info):

    assessment_query = db.session.query(Assessments).filter(Assessments.assessment_id == assessment_id).first()

    if not assessment_query:
        return jsonify({"message": "assessment not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        try:
            db.session.delete(assessment_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify ({"message": "unable to delete assessment"}), 400

        return jsonify({"message": "assessment deleted"}), 200


    return jsonify({"message": "invalid permissions"}), 403