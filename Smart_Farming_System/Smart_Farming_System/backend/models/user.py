from datetime import datetime
import re
from sqlalchemy.orm import validates
from backend.extensions import db

class User(db.Model):
    __tablename__ = 'users'

    __table_args__ = (
        db.CheckConstraint("role IN ('Administrator', 'Operator', 'Viewer')", name="chk_role"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='Operator')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    images = db.relationship('CropImage', back_populates='uploader', lazy=True, cascade='all, delete-orphan')

    @validates('username')
    def validate_username(self, key, username):
        if not username or len(username.strip()) < 3:
            raise ValueError("Username must be at least 3 characters long.")
        return username.strip()

    @validates('email')
    def validate_email(self, key, email):
        if not email or "@" not in email:
            raise ValueError("Invalid email address format.")
        return email.strip()

    @validates('role')
    def validate_role(self, key, role):
        valid_roles = ['Administrator', 'Operator', 'Viewer']
        if role not in valid_roles:
            raise ValueError(f"Role must be one of: {', '.join(valid_roles)}")
        return role

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "created_at": self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            "updated_at": self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None
        }

    def __repr__(self):
        return f"<User id={self.id} username='{self.username}' role='{self.role}'>"
