from flask import Blueprint

import controllers

program = Blueprint('program', __name__)

@program.route("/program", methods=["POST"])
def add_program():
    return controllers.add_program()

@program.route("/program/course", methods=["POST", "PUT"])
def create_program_course():
    return controllers.create_program_course()

@program.route("/programs", methods=["GET"])
def program_get_all():
    return controllers.program_get_all()

@program.route("/program/<program_id>", methods=["GET"])
def program_get_by_id(program_id):
    return controllers.program_get_by_id(program_id)

@program.route("/program/organization/<organization_id>", methods=["GET"])
def program_get_by_organization_id(organization_id):
    return controllers.program_get_by_organization_id(organization_id)

@program.route("/program/name/<program_name>", methods=["GET"])
def program_get_by_name(program_name):
    return controllers.program_get_by_name(program_name)

@program.route("/program/<program_id>", methods=["PUT"])
def program_update_by_id(program_id):
    return controllers.program_update_by_id(program_id)

@program.route("/program/delete/<program_id>", methods=["DELETE"])
def program_delete_by_id(program_id):
    return controllers.program_delete_by_id(program_id)