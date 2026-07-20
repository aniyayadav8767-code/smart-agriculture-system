from datetime import datetime
from backend.extensions import db

class CropImage(db.Model):
    __tablename__ = 'crop_images'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    image_path = db.Column(db.String(255), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    uploader = db.relationship('User', back_populates='images')
    disease_results = db.relationship('DiseaseResult', back_populates='crop_image', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "image_path": self.image_path,
            "uploaded_at": self.uploaded_at.strftime('%Y-%m-%d %H:%M:%S') if self.uploaded_at else None
        }

    def __repr__(self):
        return f"<CropImage id={self.id} user_id={self.user_id} path='{self.image_path}'>"
