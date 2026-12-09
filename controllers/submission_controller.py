from flask import jsonify, request
from datetime import datetime, timezone

from db import db
from lib.authenticate import authenticate_return_auth

from models.submission import Submissions, submission_schema, submissions_schema
from models.app_user import AppUsers
from models.assessment import Assessments
from models.student import Students
from models.enrollment import Enrollments
from models.program import Programs
from models.program_course_xref import programs_courses_association_table
from util.reflection import populate_object


@authenticate_return_auth
def add_submission(auth_info):
    post_data = request.form if request.form else request.json

    if auth_info.user.role.role_name == "super-admin" or auth_info.user.role.role_name == "student":

        assessment_id = post_data.get("assessment_id")

        if not assessment_id:
            return jsonify({"message": "assessment_id is required"}), 400

        assessment_query = db.session.query(Assessments).filter(Assessments.assessment_id == assessment_id).first()

        if not assessment_query:
            return jsonify({"message": "assessment not found"}), 404

        if auth_info.user.role.role_name == "student":
            user_id = auth_info.user.user_id
        else:
            user_id = post_data.get("user_id")

            if not user_id:
                return jsonify({"message": "user_id is required"}), 400
            
        user_query = db.session.query(AppUsers).filter(AppUsers.user_id == user_id).first()

        
        if not user_query:
            return jsonify({"message": "user not found"}), 404

        if not user_query.active:
            return jsonify({"message": "student account is inactive"}), 403

        student_query = db.session.query(Students).filter(Students.user_id == user_id).first()

        if not student_query:
            return jsonify({"message": "student not found"}), 404

        if auth_info.user.role.role_name == "student":
            enrollment_query = db.session.query(Enrollments).join(Programs, Enrollments.program_id == Programs.program_id).join(programs_courses_association_table, programs_courses_association_table.c.program_id == Programs.program_id).filter(Enrollments.user_id == user_id, programs_courses_association_table.c.course_id == assessment_query.course_id).first()

            if not enrollment_query:
                return jsonify({"message": "you are not enrolled in a program containing this course"}), 403

        new_submission = Submissions(assessment_id=assessment_id, user_id=user_id, submitted_at=datetime.now(timezone.utc), score=None, feedback=None, status="submitted")

        try:
            db.session.add(new_submission)
            db.session.commit()
        except Exception:
            db.session.rollback()
            return jsonify({"message": "unable to create submission"}), 400


        return jsonify({"message": "submission created", "result": submission_schema.dump(new_submission)}), 201
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def submission_get_all(auth_info):
    if auth_info.user.role.role_name == "super-admin":

        submissions_query = db.session.query(Submissions).all()
        
        return jsonify({"message": "submissions found", "results": submissions_schema.dump(submissions_query)}), 200
    
    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def submission_get_by_id(submission_id, auth_info):

    submission_query = db.session.query(Submissions).filter(Submissions.submission_id == submission_id).first()

    if not submission_query:
        return jsonify({"message": "submission not found"}), 404

    if auth_info.user.role.role_name == "super-admin":

        return jsonify({"message": "submission found", "result": submission_schema.dump(submission_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def submission_get_by_user_id(user_id, auth_info):
    if auth_info.user.role.role_name == "super-admin":

        submissions_query = db.session.query(Submissions).filter(Submissions.user_id == user_id).all()

        if not submissions_query:
            return jsonify({"message": "submissions not found"}), 404

        return jsonify({"message": "submissions found", "results": submissions_schema.dump(submissions_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def submission_get_by_assessment_id(assessment_id, auth_info):
    if auth_info.user.role.role_name == "super-admin":

        submissions_query = db.session.query(Submissions).filter(Submissions.assessment_id == assessment_id).all()

        if not submissions_query:
            return jsonify({"message": "submissions not found"}), 404

        return jsonify({"message": "submissions found", "results": submissions_schema.dump(submissions_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def submission_update_by_id(submission_id, auth_info):

    submission_query = db.session.query(Submissions).filter(Submissions.submission_id == submission_id).first()

    if not submission_query:
        return jsonify({"message": "submission not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        post_data = request.form if request.form else request.json

        populate_object(submission_query, post_data)

        db.session.commit()

        return jsonify({"message": "submission updated", "result": submission_schema.dump(submission_query)}), 200

    return jsonify({"message": "invalid permissions"}), 403

@authenticate_return_auth
def submission_delete_by_id(submission_id, auth_info):

    submission_query = db.session.query(Submissions).filter(Submissions.submission_id == submission_id).first()

    if not submission_query:
        return jsonify({"message": "submission not found"}), 404
    
    if auth_info.user.role.role_name == "super-admin":

        try:
            db.session.delete(submission_query)
            db.session.commit()
        except:
            db.session.rollback()
            return jsonify({"message": "unable to delete submission"}), 400

        return jsonify({"message": "submission deleted"}), 200

    return jsonify({"message": "invalid permissions"}), 403