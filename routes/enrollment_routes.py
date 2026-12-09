from flask import Blueprint

import controllers

enrollment = Blueprint("enrollment", __name__)

@enrollment.route("/enrollment", methods=["POST"])
def add_enrollment():
    return controllers.add_enrollment()

@enrollment.route("/enrollments", methods=["GET"])
def enrollment_get_all():
    return controllers.enrollment_get_all()

@enrollment.route("/enrollment/<enrollment_id>", methods=["GET"])
def enrollment_get_by_id(enrollment_id):
    return controllers.enrollment_get_by_id(enrollment_id)

@enrollment.route("/enrollment/user/<user_id>", methods=["GET"])
def enrollment_get_by_user_id(user_id):
    return controllers.enrollment_get_by_user_id(user_id)

@enrollment.route("/enrollment/program/<program_id>", methods=["GET"])
def enrollment_get_by_program_id(program_id):
    return controllers.enrollment_get_by_program_id(program_id)

@enrollment.route("/enrollment/<enrollment_id>", methods=["PUT"])
def enrollment_update_by_id(enrollment_id):
    return controllers.enrollment_update_by_id(enrollment_id)

@enrollment.route("/enrollment/delete/<enrollment_id>", methods=["DELETE"])
def enrollment_delete_by_id(enrollment_id):
    return controllers.enrollment_delete_by_id(enrollment_id)