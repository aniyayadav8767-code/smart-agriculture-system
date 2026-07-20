from datetime import datetime
from sqlalchemy.orm import validates
from backend.extensions import db

class Notification(db.Model):
    __tablename__ = 'notifications'

    __table_args__ = (
        db.CheckConstraint("type IN ('ALERT', 'WARNING', 'INFO')", name="chk_notif_type"),
        db.CheckConstraint("is_read IN (0, 1)", name="chk_notif_is_read"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)
    type = db.Column(db.String(20), nullable=False)
    is_read = db.Column(db.Integer, default=0) # using Integer to map to TINYINT(1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @validates('type')
    def validate_type(self, key, value):
        valid_types = ['ALERT', 'WARNING', 'INFO']
        if value not in valid_types:
            raise ValueError(f"Notification type must be one of: {', '.join(valid_types)}")
        return value

    @validates('is_read')
    def validate_is_read(self, key, value):
        if value not in [0, 1]:
            raise ValueError("is_read must be 0 (unread) or 1 (read).")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "message": self.message,
            "type": self.type,
            "is_read": bool(self.is_read),
            "created_at": self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

    def __repr__(self):
        return f"<Notification id={self.id} title='{self.title}' type='{self.type}' is_read={self.is_read}>"
