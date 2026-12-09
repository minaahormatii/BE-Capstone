import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db


class Students(db.Model):
    __tablename__ = "Students"

    student_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id =  db.Column(UUID(as_uuid=True), db.ForeignKey("Users.user_id"), nullable=False, unique=True)
    date_of_birth = db.Column(db.Date())
    education_level = db.Column(db.String())
    career_goal = db.Column(db.String())
    bio = db.Column(db.String())

    user = db.relationship("AppUsers", back_populates="student")
    

    def __init__(self, user_id, date_of_birth=None, education_level=None, career_goal=None, bio=None):
        self.user_id = user_id
        self.date_of_birth = date_of_birth
        self.education_level = education_level
        self.career_goal = career_goal
        self.bio = bio


    def new_student_obj():
                return Students("", None, None, None, None)


class StudentsSchema(ma.Schema):
    class Meta:
        fields = ['student_id', 'user_id', 'date_of_birth', 'education_level', 'career_goal', 'bio', 'user']

    student_id = ma.fields.UUID()
    user_id = ma.fields.UUID(required=True)
    date_of_birth = ma.fields.Date(allow_none=True)
    education_level = ma.fields.String(allow_none=True)
    career_goal = ma.fields.String(allow_none=True)
    bio = ma.fields.String(allow_none=True)

    user = ma.fields.Nested("AppUsersSchema", only=("user_id", "first_name", "last_name", "email"), dump_only=True)


student_schema = StudentsSchema()
students_schema = StudentsSchema(many=True)