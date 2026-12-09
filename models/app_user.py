import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import uuid

from db import db


class AppUsers(db.Model):
    __tablename__ = "Users"

    user_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Organizations.organization_id"), nullable=False)
    role_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Roles.role_id"), nullable=False)
    first_name = db.Column(db.String(), nullable=False)
    last_name = db.Column(db.String(), nullable=False)
    email = db.Column(db.String(), nullable=False, unique=True)
    password = db.Column(db.String(), nullable=False)
    active = db.Column(db.Boolean(), default=True)
    created_at = db.Column(db.DateTime(), default=lambda: datetime.now(timezone.utc))

    organization = db.relationship("Organizations", back_populates="users")
    auth = db.relationship("AuthTokens", back_populates="user", cascade="all, delete-orphan")
    role = db.relationship("Roles", back_populates="users")
    student = db.relationship("Students", back_populates="user", uselist=False, cascade="all, delete-orphan")
    submissions = db.relationship("Submissions", back_populates="user", cascade="all, delete-orphan")
    enrollments = db.relationship("Enrollments", back_populates="user", cascade="all, delete-orphan")


    def __init__(self, organization_id, role_id, first_name, last_name, email, password, active=True, created_at=None):
        self.organization_id = organization_id
        self.role_id = role_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.active = active
        self.created_at = created_at

    def new_user_obj():
        return AppUsers("", "", "", "", "", "", True, None)


class AppUsersSchema(ma.Schema):
    class Meta:
        fields = ["user_id", "organization_id", "role_id", "first_name", "last_name", "email", "active", "created_at", "organization", "role", "student", "submissions", "enrollments"]

    user_id = ma.fields.UUID()
    organization_id = ma.fields.UUID(required=True)
    role_id = ma.fields.UUID(required=True)
    first_name = ma.fields.String(required=True)
    last_name = ma.fields.String(required=True)
    email = ma.fields.String(required=True)
    active = ma.fields.Boolean(dump_default=True)
    created_at = ma.fields.DateTime(allow_none=True)

    organization = ma.fields.Nested("OrganizationsSchema", only=("organization_id", "organization_name", "email"), dump_only=True)
    role = ma.fields.Nested("RolesSchema", only=("role_id", "role_name"), dump_only=True)
    student = ma.fields.Nested("StudentsSchema", only=("student_id", "date_of_birth", "education_level", "career_goal", "bio"), dump_only=True)
    submissions = ma.fields.Nested("SubmissionsSchema", many=True, only=("submission_id", "assessment_id", "score", "status", "submitted_at"), dump_only=True)
    enrollments = ma.fields.Nested("EnrollmentsSchema", many=True, only=("enrollment_id", "program_id", "enrollment_date", "completion_date", "status"), dump_only=True)


user_schema = AppUsersSchema()
users_schema = AppUsersSchema(many=True)