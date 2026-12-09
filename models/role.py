import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db

class Roles(db.Model):
    __tablename__ = "Roles"

    role_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    role_name = db.Column(db.String(), nullable=False, unique=True)

    users = db.relationship("AppUsers", back_populates="role")

    def __init__(self, role_name):
        self.role_name = role_name

    def new_role_obj():
        return Roles("")


class RolesSchema(ma.Schema):
    class Meta:
        fields = ["role_id", "role_name", "users"]

    role_id = ma.fields.UUID()
    role_name = ma.fields.String(required=True)
    users = ma.fields.Nested("AppUsersSchema", many=True, only=("user_id", "first_name", "last_name", "email", "active"), dump_only=True)



role_schema = RolesSchema()
roles_schema = RolesSchema(many=True)