import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import uuid

from db import db


class Assessments(db.Model):
    __tablename__ = "Assessments"

    assessment_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    course_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Courses.course_id"), nullable=False)
    title = db.Column(db.String(), nullable=False, unique=True)
    description = db.Column(db.String())
    total_points = db.Column(db.Float())
    due_date = db.Column(db.DateTime())
    created_at = db.Column(db.DateTime(), default=lambda: datetime.now(timezone.utc))

    course = db.relationship("Courses", back_populates="assessments")
    submissions = db.relationship("Submissions", back_populates="assessment", cascade="all, delete-orphan")

    def __init__(self, course_id, title, description=None, total_points=0.0, due_date=None, created_at=None):
        self.course_id = course_id
        self.title = title
        self.description = description
        self.total_points = total_points
        self.due_date = due_date
        self.created_at = created_at

    def new_assessment_obj():
                return Assessments("", "", "", 0.0, None, None)


class AssessmentsSchema(ma.Schema):
    class Meta:
        fields = ['assessment_id', 'course_id', 'title', 'description', 'total_points', 'due_date', 'created_at', 'course', 'submissions']

    assessment_id = ma.fields.UUID()
    course_id = ma.fields.UUID(required=True)
    title = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    total_points = ma.fields.Float(allow_none=True)
    due_date = ma.fields.DateTime(allow_none=True)
    created_at = ma.fields.DateTime(allow_none=True)

    course = ma.fields.Nested("CoursesSchema", only=("course_id", "course_name", "difficulty_level", "duration_hours"), dump_only=True)
    submissions = ma.fields.Nested("SubmissionsSchema",  many=True, only=("submission_id", "user_id", "score", "submitted_at", "score", "status"), dump_only=True)


assessment_schema = AssessmentsSchema()
assessments_schema = AssessmentsSchema(many=True)