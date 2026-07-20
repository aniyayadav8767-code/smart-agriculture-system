from datetime import datetime
from sqlalchemy.orm import validates
from backend.extensions import db

class SensorData(db.Model):
    __tablename__ = 'sensor_data'

    __table_args__ = (
        db.CheckConstraint("temperature BETWEEN -40.0 AND 80.0", name="chk_temperature"),
        db.CheckConstraint("humidity BETWEEN 0.0 AND 100.0", name="chk_humidity"),
        db.CheckConstraint("soil_moisture BETWEEN 0.0 AND 100.0", name="chk_soil_moisture"),
        db.CheckConstraint("soil_temperature BETWEEN -40.0 AND 80.0", name="chk_soil_temperature"),
        db.CheckConstraint("light_intensity >= 0.0", name="chk_light_intensity"),
        db.CheckConstraint("water_level BETWEEN 0.0 AND 100.0", name="chk_water_level"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    node_id = db.Column(db.String(50), nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    soil_moisture = db.Column(db.Float, nullable=False)
    soil_temperature = db.Column(db.Float, nullable=False)
    light_intensity = db.Column(db.Float, nullable=False)
    water_level = db.Column(db.Float, nullable=False)
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)

    @validates('temperature')
    def validate_temperature(self, key, value):
        if not (-40.0 <= value <= 80.0):
            raise ValueError("Temperature must be between -40.0 and 80.0°C.")
        return value

    @validates('humidity')
    def validate_humidity(self, key, value):
        if not (0.0 <= value <= 100.0):
            raise ValueError("Humidity must be between 0.0 and 100.0%.")
        return value

    @validates('soil_moisture')
    def validate_soil_moisture(self, key, value):
        if not (0.0 <= value <= 100.0):
            raise ValueError("Soil moisture must be between 0.0 and 100.0%.")
        return value

    @validates('soil_temperature')
    def validate_soil_temperature(self, key, value):
        if not (-40.0 <= value <= 80.0):
            raise ValueError("Soil temperature must be between -40.0 and 80.0°C.")
        return value

    @validates('light_intensity')
    def validate_light_intensity(self, key, value):
        if value < 0.0:
            raise ValueError("Light intensity cannot be negative.")
        return value

    @validates('water_level')
    def validate_water_level(self, key, value):
        if not (0.0 <= value <= 100.0):
            raise ValueError("Water level must be between 0.0 and 100.0%.")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "node_id": self.node_id,
            "temperature": self.temperature,
            "humidity": self.humidity,
            "soil_moisture": self.soil_moisture,
            "soil_temperature": self.soil_temperature,
            "light_intensity": self.light_intensity,
            "water_level": self.water_level,
            "recorded_at": self.recorded_at.strftime('%Y-%m-%d %H:%M:%S') if self.recorded_at else None
        }

    def __repr__(self):
        return f"<SensorData id={self.id} node_id='{self.node_id}' recorded_at='{self.recorded_at}'>"
