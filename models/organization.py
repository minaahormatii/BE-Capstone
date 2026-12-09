import marshmallow as ma
from datetime import datetime, timezone
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db

class Organizations(db.Model):
    __tablename__ = "Organizations"

    organization_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_name = db.Column(db.String(), nullable=False, unique=True)
    email = db.Column(db.String(), nullable=False, unique=True)
    phone = db.Column(db.String())
    address = db.Column(db.String())
    created_at = db.Column(db.DateTime(), default=lambda: datetime.now(timezone.utc))

    users = db.relationship("AppUsers", back_populates="organization", cascade="all, delete-orphan")
    programs = db.relationship("Programs", back_populates="organization", cascade="all, delete-orphan")

    def __init__(self, organization_name, email, phone=None, address=None, created_at=None):
        self.organization_name = organization_name
        self.email = email
        self.phone = phone
        self.address = address
        self.created_at = created_at

    def new_org_obj():
        return Organizations("", "", None, None, None)


class OrganizationsSchema(ma.Schema):
    class Meta:
        fields = ["organization_id", "organization_name", "email", "phone", "address", "created_at", "users", "programs"]

    organization_id = ma.fields.UUID()
    organization_name = ma.fields.String(required=True)
    email = ma.fields.String(required=True)
    phone = ma.fields.String(allow_none=True)
    address = ma.fields.String(allow_none=True)
    created_at = ma.fields.DateTime(allow_none=True)
    

    users = ma.fields.Nested("AppUsersSchema", many=True, only=("user_id", "first_name", "last_name", "email"), dump_only=True)
    programs = ma.fields.Nested("ProgramsSchema", many=True, only=("program_id", "program_name", "status"), dump_only=True)


organization_schema = OrganizationsSchema()
organizations_schema = OrganizationsSchema(many=True)