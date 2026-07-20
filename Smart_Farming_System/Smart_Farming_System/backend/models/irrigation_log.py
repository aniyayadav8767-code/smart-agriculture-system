from datetime import datetime
from sqlalchemy.orm import validates
from backend.extensions import db

class IrrigationLog(db.Model):
    __tablename__ = 'irrigation_logs'

    __table_args__ = (
        db.CheckConstraint("action IN ('START', 'STOP')", name="chk_irrigation_action"),
        db.CheckConstraint("source IN ('MANUAL', 'AUTOMATIC', 'RULE_ENGINE')", name="chk_irrigation_source"),
        db.CheckConstraint("duration_seconds >= 0", name="chk_irrigation_duration"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    node_id = db.Column(db.String(50), nullable=False)
    action = db.Column(db.String(10), nullable=False)
    source = db.Column(db.String(20), nullable=False)
    duration_seconds = db.Column(db.Integer, default=0)
    logged_at = db.Column(db.DateTime, default=datetime.utcnow)

    @validates('action')
    def validate_action(self, key, value):
        valid_actions = ['START', 'STOP']
        if value not in valid_actions:
            raise ValueError(f"Action must be one of: {', '.join(valid_actions)}")
        return value

    @validates('source')
    def validate_source(self, key, value):
        valid_sources = ['MANUAL', 'AUTOMATIC', 'RULE_ENGINE']
        if value not in valid_sources:
            raise ValueError(f"Source must be one of: {', '.join(valid_sources)}")
        return value

    @validates('duration_seconds')
    def validate_duration_seconds(self, key, value):
        if value < 0:
            raise ValueError("Duration seconds cannot be negative.")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "node_id": self.node_id,
            "action": self.action,
            "source": self.source,
            "duration_seconds": self.duration_seconds,
            "logged_at": self.logged_at.strftime('%Y-%m-%d %H:%M:%S') if self.logged_at else None
        }

    def __repr__(self):
        return f"<IrrigationLog id={self.id} node='{self.node_id}' action='{self.action}' source='{self.source}'>"
