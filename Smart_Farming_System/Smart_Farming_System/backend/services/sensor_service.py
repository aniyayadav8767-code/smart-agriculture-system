from datetime import datetime
from backend.extensions import db
from backend.models.sensor import SensorData
from backend.services.system_log_service import SystemLogService
from backend.services.notification_service import NotificationService
from backend.config import Config

class SensorService:
    @staticmethod
    def get_latest_sensor_data(node_id: str = None) -> SensorData:
        """Retrieves the single most recent sensor record."""
        query = SensorData.query
        if node_id:
            query = query.filter_by(node_id=node_id)
        return query.order_by(SensorData.recorded_at.desc()).first()

    @staticmethod
    def get_sensor_history(node_id: str = None, limit: int = 20):
        """Retrieves historical sensor records sorted chronologically descending."""
        query = SensorData.query
        if node_id:
            query = query.filter_by(node_id=node_id)
        return query.order_by(SensorData.recorded_at.desc()).limit(limit).all()

    @staticmethod
    def create_sensor_reading(node_id: str, temperature: float, humidity: float, 
                              soil_moisture: float, soil_temperature: float, 
                              light_intensity: float, water_level: float) -> SensorData:
        """Validates and stores a new IoT sensor telemetry reading and checks alerts."""
        if not node_id:
            raise ValueError("node_id is required.")

        reading = SensorData(
            node_id=node_id,
            temperature=temperature,
            humidity=humidity,
            soil_moisture=soil_moisture,
            soil_temperature=soil_temperature,
            light_intensity=light_intensity,
            water_level=water_level
        )

        try:
            db.session.add(reading)
            db.session.commit()
            SystemLogService.log("SENSOR_HANDLER", "INFO", f"Saved sensor values for {node_id}")
            
            # Check thresholds and trigger alerts
            SensorService._evaluate_thresholds(node_id, temperature, humidity, soil_temperature, water_level)
            
            return reading
        except Exception as e:
            db.session.rollback()
            raise RuntimeError(f"Failed to save telemetry: {e}")

    @staticmethod
    def _evaluate_thresholds(node_id: str, temp: float, hum: float, s_temp: float, water_level: float):
        """Helper to create notifications if telemetry crosses configured crop margins."""
        cfg = Config()
        
        if temp > cfg.TEMP_MAX:
            NotificationService.create_notification(
                "High Temperature Alert",
                f"Node '{node_id}' detected temperature of {temp}°C (Limit: {cfg.TEMP_MAX}°C). Maintain shading.",
                "WARNING"
            )
        elif temp < cfg.TEMP_MIN:
            NotificationService.create_notification(
                "Low Temperature Alert",
                f"Node '{node_id}' detected temperature of {temp}°C (Limit: {cfg.TEMP_MIN}°C). Heat regulation recommended.",
                "WARNING"
            )

        if hum > cfg.HUMIDITY_MAX:
            NotificationService.create_notification(
                "High Humidity Alert",
                f"Node '{node_id}' registered humidity at {hum}% (Limit: {cfg.HUMIDITY_MAX}%). Outbreak risk raised.",
                "WARNING"
            )

        if s_temp > cfg.SOIL_TEMP_MAX:
            NotificationService.create_notification(
                "Soil Heat Alert",
                f"Node '{node_id}' soil temperature reached {s_temp}°C (Limit: {cfg.SOIL_TEMP_MAX}°C). Add mulch layer.",
                "WARNING"
            )

        if water_level < cfg.WATER_LEVEL_MIN:
            NotificationService.create_notification(
                "Low Supply Tank Warning",
                f"Water level in supply tank dropped to {water_level}% (Limit: {cfg.WATER_LEVEL_MIN}%). Refill immediately.",
                "ALERT"
            )
