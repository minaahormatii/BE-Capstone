import marshmallow as ma
from datetime import datetime, timezone
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db


class AuthTokens(db.Model):
    __tablename__ = "AuthTokens"

    auth_token = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Users.user_id"), nullable=False)
    token = db.Column(db.String(), unique=True, nullable=False)
    expiration = db.Column(db.DateTime(), nullable=False)
    created_at = db.Column(db.DateTime(), default=lambda: datetime.now(timezone.utc))


    user = db.relationship("AppUsers", back_populates="auth")

    def __init__(self, user_id, token, expiration, created_at=None):
        self.user_id = user_id
        self.token = token
        self.expiration = expiration
        self.created_at = created_at


class AuthTokensSchema(ma.Schema):
    class Meta:
        fields = ["auth_token", "user_id", "token", "expiration", "created_at", "user"]

    auth_token = ma.fields.UUID()
    user_id = ma.fields.UUID(required=True)
    token = ma.fields.String(required=True)
    expiration = ma.fields.DateTime(required=True)
    created_at = ma.fields.DateTime(allow_none=True)


    user = ma.fields.Nested("AppUsersSchema", dump_only=True)


auth_token_schema = AuthTokensSchema()