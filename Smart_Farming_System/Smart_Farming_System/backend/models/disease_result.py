from datetime import datetime
from sqlalchemy.orm import validates
from backend.extensions import db

class DiseaseResult(db.Model):
    __tablename__ = 'disease_results'

    __table_args__ = (
        db.CheckConstraint("confidence BETWEEN 0.0 AND 100.0", name="chk_confidence"),
        db.CheckConstraint("status IN ('Active', 'Resolved')", name="chk_disease_status"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    image_id = db.Column(db.Integer, db.ForeignKey('crop_images.id', ondelete='CASCADE'), nullable=False)
    disease_name = db.Column(db.String(100), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='Active')
    recommendation = db.Column(db.Text, nullable=True)
    detected_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    crop_image = db.relationship('CropImage', back_populates='disease_results')

    @validates('confidence')
    def validate_confidence(self, key, value):
        if not (0.0 <= value <= 100.0):
            raise ValueError("Confidence must be between 0.0 and 100.0%.")
        return value

    @validates('status')
    def validate_status(self, key, value):
        valid_statuses = ['Active', 'Resolved']
        if value not in valid_statuses:
            raise ValueError(f"Status must be one of: {', '.join(valid_statuses)}")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "image_id": self.image_id,
            "disease_name": self.disease_name,
            "confidence": self.confidence,
            "status": self.status,
            "recommendation": self.recommendation,
            "detected_at": self.detected_at.strftime('%Y-%m-%d %H:%M:%S') if self.detected_at else None
        }

    def __repr__(self):
        return f"<DiseaseResult id={self.id} disease='{self.disease_name}' status='{self.status}'>"
