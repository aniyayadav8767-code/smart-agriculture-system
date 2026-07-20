from datetime import datetime
from sqlalchemy.orm import validates
from backend.extensions import db

class Prediction(db.Model):
    __tablename__ = 'predictions'

    __table_args__ = (
        db.CheckConstraint("accuracy_score IS NULL OR (accuracy_score BETWEEN 0.0 AND 1.0)", name="chk_accuracy_score"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    type = db.Column(db.String(50), nullable=False)
    input_params = db.Column(db.JSON, nullable=False)
    result = db.Column(db.JSON, nullable=False)
    accuracy_score = db.Column(db.Float, nullable=True)
    predicted_at = db.Column(db.DateTime, default=datetime.utcnow)

    @validates('accuracy_score')
    def validate_accuracy_score(self, key, value):
        if value is not None and not (0.0 <= value <= 1.0):
            raise ValueError("Accuracy score must be between 0.0 and 1.0.")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "type": self.type,
            "input_params": self.input_params,
            "result": self.result,
            "accuracy_score": self.accuracy_score,
            "predicted_at": self.predicted_at.strftime('%Y-%m-%d %H:%M:%S') if self.predicted_at else None
        }

    def __repr__(self):
        return f"<Prediction id={self.id} type='{self.type}' accuracy={self.accuracy_score}>"
