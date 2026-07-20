from backend.models.prediction import Prediction

class PredictionService:
    @staticmethod
    def get_latest_prediction(pred_type: str = None) -> Prediction:
        """Fetches the last generated prediction run by type."""
        query = Prediction.query
        if pred_type:
            query = query.filter_by(type=pred_type)
        return query.order_by(Prediction.predicted_at.desc()).first()

    @staticmethod
    def get_prediction_history(limit: int = 10):
        """Retrieves prediction runs log history."""
        return Prediction.query.order_by(Prediction.predicted_at.desc()).limit(limit).all()
