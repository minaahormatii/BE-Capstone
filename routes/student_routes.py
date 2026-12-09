from flask import Blueprint

import controllers

student = Blueprint("student", __name__)

@student.route("/student", methods=["POST"])
def add_student():
    return controllers.add_student()

@student.route("/students", methods=["GET"])
def student_get_all():
    return controllers.student_get_all()

@student.route("/student/<student_id>", methods=["GET"])
def student_get_by_id(student_id):
    return controllers.student_get_by_id(student_id)

@student.route("/student/user/<user_id>", methods=["GET"])
def student_get_by_user_id(user_id):
    return controllers.student_get_by_user_id(user_id)

@student.route("/student/<student_id>", methods=["PUT"])
def student_update_by_id(student_id):
    return controllers.student_update_by_id(student_id)

@student.route("/student/delete/<student_id>", methods=["DELETE"])
def student_delete_by_id(student_id):
    return controllers.student_delete_by_id(student_id)