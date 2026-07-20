from backend.extensions import db
from backend.models.crop_image import CropImage
from backend.models.disease_result import DiseaseResult
from backend.services.system_log_service import SystemLogService

class DiseaseService:
    @staticmethod
    def save_crop_image(user_id: int, image_path: str) -> CropImage:
        """Registers an uploaded leaf photo reference in the crop_images table."""
        if not image_path:
            raise ValueError("Image path is required.")

        img = CropImage(user_id=user_id, image_path=image_path)
        try:
            db.session.add(img)
            db.session.commit()
            SystemLogService.log("DISEASE_SERVICE", "INFO", f"Registered crop image uploaded by user_id {user_id}")
            return img
        except Exception as e:
            db.session.rollback()
            SystemLogService.log("DISEASE_SERVICE", "ERROR", f"Failed registering crop image: {e}")
            raise RuntimeError(f"Database error: {e}")

    @staticmethod
    def get_disease_history(limit: int = 20):
        """Retrieves historical classification list joined with crop image details."""
        return db.session.query(
            DiseaseResult.id,
            CropImage.image_path,
            DiseaseResult.disease_name,
            DiseaseResult.confidence,
            DiseaseResult.status,
            DiseaseResult.recommendation,
            DiseaseResult.detected_at
        ).join(CropImage, DiseaseResult.image_id == CropImage.id)\
         .order_by(DiseaseResult.detected_at.desc())\
         .limit(limit)\
         .all()
