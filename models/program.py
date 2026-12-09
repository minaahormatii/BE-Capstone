import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import uuid

from db import db
from models.program_course_xref import programs_courses_association_table


class Programs(db.Model):
    __tablename__ = "Programs"

    program_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id =  db.Column(UUID(as_uuid=True), db.ForeignKey("Organizations.organization_id"), nullable=False)
    program_name = db.Column(db.String(), nullable=False, unique=True)
    description = db.Column(db.String())
    start_date = db.Column(db.Date())
    end_date = db.Column(db.Date())
    status = db.Column(db.String())
    created_at = db.Column(db.DateTime(), default=lambda: datetime.now(timezone.utc))

    organization = db.relationship("Organizations", back_populates="programs")
    courses = db.relationship("Courses", secondary=programs_courses_association_table, back_populates="programs")
    enrollments = db.relationship("Enrollments", back_populates="program", cascade="all, delete-orphan")


    def __init__(self, organization_id, program_name, description=None, start_date=None, end_date=None, status=None, created_at=None):
        self.organization_id = organization_id
        self.program_name = program_name
        self.description = description
        self.start_date = start_date
        self.end_date = end_date
        self.status = status
        self.created_at = created_at


    def new_program_obj():
                return Programs("", "", None, None, None, None, None)


class ProgramsSchema(ma.Schema):
    class Meta:
        fields = ['program_id', 'organization_id', 'program_name', 'description', 'start_date', 'end_date', 'status', 'created_at', 'organization', 'courses', 'enrollments']

    program_id = ma.fields.UUID()
    organization_id = ma.fields.UUID(required=True)
    program_name = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    start_date = ma.fields.Date(allow_none=True)
    end_date = ma.fields.Date(allow_none=True)
    status = ma.fields.String(allow_none=True)
    created_at = ma.fields.DateTime(allow_none=True)
    organization = ma.fields.Nested("OrganizationsSchema", only=("organization_id", "organization_name", "email"), dump_only=True)
    courses = ma.fields.Nested("CoursesSchema", many=True, only=("course_id", "course_name", "difficulty_level", "duration_hours"), dump_only=True)
    enrollments = ma.fields.Nested("EnrollmentsSchema", many=True, only=("enrollment_id", "user_id", "enrollment_date", "status"), dump_only=True)



program_schema = ProgramsSchema()
programs_schema = ProgramsSchema(many=True)