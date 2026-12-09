import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import uuid

from db import db
from models.program_course_xref import programs_courses_association_table


class Courses(db.Model):
    __tablename__ = "Courses"

    course_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    course_name = db.Column(db.String(), nullable=False, unique=True)
    description = db.Column(db.String())
    duration_hours = db.Column(db.Integer())
    difficulty_level = db.Column(db.String())
    created_at = db.Column(db.DateTime(), default=lambda: datetime.now(timezone.utc))

    assessments = db.relationship("Assessments", back_populates="course", cascade="all, delete-orphan")
    programs = db.relationship("Programs", secondary=programs_courses_association_table, back_populates="courses")


    def __init__(self, course_name, description, duration_hours=0, difficulty_level=None, created_at=None):
        self.course_name = course_name
        self.description = description
        self.duration_hours = duration_hours
        self.difficulty_level = difficulty_level
        self.created_at = created_at

    def new_course_obj():
                return Courses("", "", 0, None, None)


class CoursesSchema(ma.Schema):
    class Meta:
        fields = ['course_id', 'course_name', 'description', 'duration_hours', 'difficulty_level', 'created_at', 'assessments', 'programs']

    course_id = ma.fields.UUID()
    course_name = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    duration_hours = ma.fields.Integer(allow_none=True)
    difficulty_level = ma.fields.String(allow_none=True)
    created_at = ma.fields.DateTime(allow_none=True)
    assessments = ma.fields.Nested("AssessmentsSchema", many=True, only=("assessment_id", "title", "total_points", "due_date"), dump_only=True)
    programs = ma.fields.Nested("ProgramsSchema", many=True, only=("program_id", "program_name", "status"), dump_only=True)


course_schema = CoursesSchema()
courses_schema = CoursesSchema(many=True)