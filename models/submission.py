import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime, timezone

from db import db


class Submissions(db.Model):
    __tablename__ = "Submissions"

    submission_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    assessment_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Assessments.assessment_id"), nullable=False)
    user_id =  db.Column(UUID(as_uuid=True), db.ForeignKey("Users.user_id"), nullable=False)
    submitted_at = db.Column(db.DateTime(), default=lambda: datetime.now(timezone.utc))
    score = db.Column(db.Float())
    feedback = db.Column(db.String())
    status = db.Column(db.String())

    assessment = db.relationship("Assessments", back_populates="submissions")
    user = db.relationship("AppUsers", back_populates="submissions")

    

    def __init__(self, assessment_id, user_id, submitted_at=None, score=None, feedback=None, status=None):
        self.assessment_id = assessment_id
        self.user_id = user_id
        self.submitted_at = submitted_at
        self.score = score
        self.feedback = feedback
        self.status = status


    def new_submission_obj():
                return Submissions("", "", None, None, None, None)


class SubmissionsSchema(ma.Schema):
    class Meta:
        fields = ['submission_id', 'assessment_id', 'user_id', 'submitted_at', 'score', 'feedback', 'status', 'assessment', 'user']

    submission_id = ma.fields.UUID()
    assessment_id = ma.fields.UUID(required=True)
    user_id = ma.fields.UUID(required=True)
    submitted_at = ma.fields.DateTime(allow_none=True)
    score = ma.fields.Float(allow_none=True)
    feedback = ma.fields.String(allow_none=True)
    status = ma.fields.String(allow_none=True)

    assessment = ma.fields.Nested("AssessmentsSchema", only=("assessment_id", "title", "total_points", "due_date"), dump_only=True)
    user = ma.fields.Nested("AppUsersSchema", only=("user_id", "first_name", "last_name", "email"), dump_only=True)


submission_schema = SubmissionsSchema()
submissions_schema = SubmissionsSchema(many=True)