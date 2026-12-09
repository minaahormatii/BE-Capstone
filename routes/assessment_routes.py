from flask import Blueprint

import controllers

assessment = Blueprint("assessment", __name__)

@assessment.route("/assessment", methods=["POST"])
def add_assessment():
    return controllers.add_assessment()

@assessment.route("/assessments", methods=["GET"])
def assessment_get_all():
    return controllers.assessment_get_all()

@assessment.route("/assessment/<assessment_id>", methods=["GET"])
def assessment_get_by_id(assessment_id):
    return controllers.assessment_get_by_id(assessment_id)

@assessment.route("/assessment/course/<course_id>", methods=["GET"])
def assessment_get_by_course_id(course_id):
    return controllers.assessment_get_by_course_id(course_id)

@assessment.route("/assessments/title/<title>", methods=["GET"])
def assessment_get_by_title(title):
    return controllers.assessment_get_by_title(title)

@assessment.route("/assessment/<assessment_id>", methods=["PUT"])
def assessment_update_by_id(assessment_id):
    return controllers.assessment_update_by_id(assessment_id)

@assessment.route("/assessment/delete/<assessment_id>", methods=["DELETE"])
def assessment_delete_by_id(assessment_id):
    return controllers.assessment_delete_by_id(assessment_id)