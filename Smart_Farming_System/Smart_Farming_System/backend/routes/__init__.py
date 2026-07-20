from backend.routes.auth_routes import auth_routes_bp
from backend.routes.dashboard_routes import dashboard_routes_bp
from backend.routes.sensor_routes import sensor_routes_bp
from backend.routes.weather_routes import weather_routes_bp
from backend.routes.disease_routes import disease_routes_bp
from backend.routes.prediction_routes import prediction_routes_bp
from backend.routes.irrigation_routes import irrigation_routes_bp
from backend.routes.notification_routes import notification_routes_bp

__all__ = [
    'auth_routes_bp',
    'dashboard_routes_bp',
    'sensor_routes_bp',
    'weather_routes_bp',
    'disease_routes_bp',
    'prediction_routes_bp',
    'irrigation_routes_bp',
    'notification_routes_bp'
]
