from flask import Blueprint

import controllers

organization = Blueprint("organization", __name__)

@organization.route("/organization", methods=["POST"])
def add_organization():
    return controllers.add_organization()

@organization.route("/organizations", methods=["GET"])
def organization_get_all():
    return controllers.organization_get_all()

@organization.route("/organization/<organization_id>", methods=["GET"])
def organization_get_by_id(organization_id):
    return controllers.organization_get_by_id(organization_id)

@organization.route("/organization/name/<organization_name>", methods=["GET"])
def organization_get_by_name(organization_name):
    return controllers.organization_get_by_name(organization_name)

@organization.route("/organization/email/<email>", methods=["GET"])
def organization_get_by_email(email):
    return controllers.organization_get_by_email(email)

@organization.route("/organization/<organization_id>", methods=["PUT"])
def organization_update_by_id(organization_id):
    return controllers.organization_update_by_id(organization_id)

@organization.route("/organization/delete/<organization_id>", methods=["DELETE"])
def organization_delete_by_id(organization_id):
    return controllers.organization_delete_by_id(organization_id)