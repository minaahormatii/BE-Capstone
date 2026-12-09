from flask import Blueprint

import controllers

submission = Blueprint("submission", __name__)

@submission.route("/submission", methods=["POST"])
def add_submission():
    return controllers.add_submission()

@submission.route("/submissions", methods=["GET"])
def submission_get_all():
    return controllers.submission_get_all()

@submission.route("/submission/<submission_id>", methods=["GET"])
def submission_get_by_id(submission_id):
    return controllers.submission_get_by_id(submission_id)

@submission.route("/submission/user/<user_id>", methods=["GET"])
def submission_get_by_user_id(user_id):
    return controllers.submission_get_by_user_id(user_id)

@submission.route("/submission/assessment/<assessment_id>", methods=["GET"])
def submission_get_by_assessment_id(assessment_id):
    return controllers.submission_get_by_assessment_id(assessment_id)

@submission.route("/submission/<submission_id>", methods=["PUT"])
def submission_update_by_id(submission_id):
    return controllers.submission_update_by_id(submission_id)

@submission.route("/submission/delete/<submission_id>", methods=["DELETE"])
def submission_delete_by_id(submission_id):
    return controllers.submission_delete_by_id(submission_id)