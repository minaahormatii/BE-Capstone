from flask import Blueprint

import controllers

role = Blueprint("role", __name__)

@role.route("/role", methods=["POST"])
def add_role():
    return controllers.add_role()

@role.route("/roles", methods=["GET"])
def role_get_all():
    return controllers.role_get_all()

@role.route("/role/<role_id>", methods=["GET"])
def role_get_by_id(role_id):
    return controllers.role_get_by_id(role_id)

@role.route("/role/name/<role_name>", methods=["GET"])
def role_get_by_name(role_name):
    return controllers.role_get_by_name(role_name)

@role.route("/role/<role_id>", methods=["PUT"])
def role_update_by_id(role_id):
    return controllers.role_update_by_id(role_id)

@role.route("/role/delete/<role_id>", methods=["DELETE"])
def role_delete_by_id(role_id):
    return controllers.role_delete_by_id(role_id)