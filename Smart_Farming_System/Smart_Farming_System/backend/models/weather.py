from datetime import datetime
from sqlalchemy.orm import validates
from backend.extensions import db

class WeatherData(db.Model):
    __tablename__ = 'weather_data'

    __table_args__ = (
        db.CheckConstraint("temp BETWEEN -60.0 AND 60.0", name="chk_weather_temp"),
        db.CheckConstraint("humidity BETWEEN 0.0 AND 100.0", name="chk_weather_humidity"),
        db.CheckConstraint("rain_probability BETWEEN 0.0 AND 1.0", name="chk_rain_probability"),
        db.CheckConstraint("pressure BETWEEN 800.0 AND 1200.0", name="chk_weather_pressure"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    temp = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    condition_desc = db.Column(db.String(100), nullable=False)
    rain_probability = db.Column(db.Float, default=0.0)
    pressure = db.Column(db.Float, nullable=False)
    fetched_at = db.Column(db.DateTime, default=datetime.utcnow)

    @validates('temp')
    def validate_temp(self, key, value):
        if not (-60.0 <= value <= 60.0):
            raise ValueError("Weather temperature must be between -60.0 and 60.0°C.")
        return value

    @validates('humidity')
    def validate_humidity(self, key, value):
        if not (0.0 <= value <= 100.0):
            raise ValueError("Weather humidity must be between 0.0 and 100.0%.")
        return value

    @validates('rain_probability')
    def validate_rain_probability(self, key, value):
        if not (0.0 <= value <= 1.0):
            raise ValueError("Rain probability must be between 0.0 and 1.0.")
        return value

    @validates('pressure')
    def validate_pressure(self, key, value):
        if not (800.0 <= value <= 1200.0):
            raise ValueError("Atmospheric pressure must be between 800.0 and 1200.0 hPa.")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "temp": self.temp,
            "humidity": self.humidity,
            "condition_desc": self.condition_desc,
            "rain_probability": self.rain_probability,
            "pressure": self.pressure,
            "fetched_at": self.fetched_at.strftime('%Y-%m-%d %H:%M:%S') if self.fetched_at else None
        }

    def __repr__(self):
        return f"<WeatherData id={self.id} temp={self.temp} condition='{self.condition_desc}'>"
