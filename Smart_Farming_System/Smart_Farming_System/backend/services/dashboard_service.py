from backend.services.sensor_service import SensorService
from backend.services.weather_service import WeatherService
from backend.services.notification_service import NotificationService
from backend.services.irrigation_service import IrrigationService
from backend.models.disease_result import DiseaseResult

class DashboardService:
    @staticmethod
    def get_dashboard_summary(node_id: str = None) -> dict:
        """Assembles dashboard overview metrics."""
        latest_sensor = SensorService.get_latest_sensor_data(node_id)
        latest_weather = WeatherService.get_latest_weather()
        unread_notifications = NotificationService.get_notifications(unread_only=True, limit=5)
        pump_state = IrrigationService.get_pump_status(node_id)
        
        # Count active disease detections
        active_infections_count = DiseaseResult.query.filter_by(status='Active').count()
        active_infections = DiseaseResult.query.filter_by(status='Active').limit(5).all()

        return {
            "sensors": latest_sensor.to_dict() if latest_sensor else None,
            "weather": latest_weather.to_dict() if latest_weather else {
                "temp": 28.0,
                "humidity": 65.0,
                "condition_desc": "Sunny",
                "rain_probability": 0.0,
                "pressure": 1013.0
            },
            "alerts": [notif.to_dict() for notif in unread_notifications],
            "pump_status": pump_state,
            "crop_health": {
                "status": "Optimal" if active_infections_count == 0 else "Risk Detected",
                "active_infections_count": active_infections_count,
                "active_infections": [inf.to_dict() for inf in active_infections]
            }
        }
