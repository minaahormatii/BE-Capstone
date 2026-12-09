from db import db


programs_courses_association_table = db.Table(
    "ProgramsCoursesXref",
    db.Model.metadata,
    db.Column("program_id", db.ForeignKey("Programs.program_id", ondelete="CASCADE"), primary_key=True),
    db.Column("course_id", db.ForeignKey("Courses.course_id", ondelete="CASCADE"), primary_key=True)
)
