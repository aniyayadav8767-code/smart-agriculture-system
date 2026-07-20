from datetime import datetime
from sqlalchemy.orm import validates
from backend.extensions import db

class SystemLog(db.Model):
    __tablename__ = 'system_logs'

    __table_args__ = (
        db.CheckConstraint("log_level IN ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL')", name="chk_sys_log_level"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    module_name = db.Column(db.String(50), nullable=False)
    log_level = db.Column(db.String(15), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @validates('log_level')
    def validate_log_level(self, key, value):
        valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        if value not in valid_levels:
            raise ValueError(f"Log level must be one of: {', '.join(valid_levels)}")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "module_name": self.module_name,
            "log_level": self.log_level,
            "message": self.message,
            "created_at": self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

    def __repr__(self):
        return f"<SystemLog id={self.id} module='{self.module_name}' level='{self.log_level}'>"
