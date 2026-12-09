from flask import Blueprint

import controllers

course = Blueprint('course', __name__)

@course.route("/course", methods=["POST"])
def add_course():
    return controllers.add_course()

@course.route("/courses", methods=["GET"])
def course_get_all():
    return controllers.course_get_all()

@course.route("/course/<course_id>", methods=["GET"])
def course_get_by_id(course_id):
    return controllers.course_get_by_id(course_id)

@course.route("/course/name/<course_name>", methods=["GET"])
def course_get_by_name(course_name):
    return controllers.course_get_by_name(course_name)

@course.route("/course/difficulty/<difficulty_level>", methods=["GET"])
def course_get_by_difficulty(difficulty_level):
    return controllers.course_get_by_difficulty(difficulty_level)

@course.route("/course/<course_id>", methods=["PUT"])
def course_update_by_id(course_id):
    return controllers.course_update_by_id(course_id)

@course.route("/course/delete/<course_id>", methods=["DELETE"])
def course_delete_by_id(course_id):
    return controllers.course_delete_by_id(course_id)