from backend.models.weather import WeatherData

class WeatherService:
    @staticmethod
    def get_latest_weather() -> WeatherData:
        """Retrieves the single latest weather dataset fetched."""
        return WeatherData.query.order_by(WeatherData.fetched_at.desc()).first()

    @staticmethod
    def get_weather_history(limit: int = 10):
        """Retrieves historical weather updates sorted descending."""
        return WeatherData.query.order_by(WeatherData.fetched_at.desc()).limit(limit).all()
