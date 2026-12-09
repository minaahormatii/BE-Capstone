import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import uuid

from db import db


class Enrollments(db.Model):
    __tablename__ = "Enrollments"

    enrollment_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id =  db.Column(UUID(as_uuid=True), db.ForeignKey("Users.user_id"), nullable=False)
    program_id =  db.Column(UUID(as_uuid=True), db.ForeignKey("Programs.program_id"), nullable=False)
    enrollment_date = db.Column(db.DateTime(), nullable=False, default=lambda: datetime.now(timezone.utc))
    completion_date = db.Column(db.DateTime())
    status = db.Column(db.String())

    user = db.relationship("AppUsers", back_populates="enrollments")
    program = db.relationship("Programs", back_populates="enrollments")


    def __init__(self, user_id, program_id, enrollment_date=None, completion_date=None, status=None):
        self.user_id = user_id
        self.program_id = program_id
        self.enrollment_date = enrollment_date
        self.completion_date = completion_date
        self.status = status


    def new_enrollment_obj():
                return Enrollments("", "", None, None, None)


class EnrollmentsSchema(ma.Schema):
    class Meta:
        fields = ['enrollment_id', 'user_id', 'program_id', 'enrollment_date', 'completion_date', 'status', 'user', 'program']

    enrollment_id = ma.fields.UUID()
    user_id = ma.fields.UUID(required=True)
    program_id = ma.fields.UUID(required=True)
    enrollment_date = ma.fields.DateTime(allow_none=True)
    completion_date = ma.fields.DateTime(allow_none=True)
    status = ma.fields.String(allow_none=True)
    user = ma.fields.Nested("AppUsersSchema", only=("user_id", "first_name", "last_name", "email"), dump_only=True)
    program = ma.fields.Nested("ProgramsSchema", only=("program_id", "program_name", "status"), dump_only=True)


enrollment_schema = EnrollmentsSchema()
enrollments_schema = EnrollmentsSchema(many=True)