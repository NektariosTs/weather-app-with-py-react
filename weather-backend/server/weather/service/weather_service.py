from datetime import datetime, timedelta
import requests
from server.weather.repository.weather_repository import WeatherRepository
from server.weather.schemas.weather_schema import WeatherSchema
import logging

logging.basicConfig(level=logging.INFO)

class WeatherService:
    def __init__(self, repository: WeatherRepository):
        self.repository = repository
        self.cache_duration = timedelta(minutes=60)  # Cache 1 hour

    def get_weather(self, city: str) -> WeatherSchema:
        latest = self.repository.get_latest_weather(city)
        now = datetime.utcnow()

        if latest and isinstance(latest.time, datetime):
            if (now - latest.time) < self.cache_duration:
                return WeatherSchema.from_orm(latest)

        # Fetch from API
        weather_data = self.fetch_weather_from_api(city)
        logging.info(f"Fetched weather data: {weather_data}")

        # Save new data
        saved = self.repository.add_weather(
            city=city,
            temperature=weather_data['temperature'],
            windspeed=weather_data['windspeed'],
            condition=weather_data['condition'],
            time=weather_data['time']
        )

        return WeatherSchema.from_orm(saved)

    def fetch_weather_from_api(self, city: str) -> dict:
        lat, lon = 37.9838, 23.7275  # Default Athens
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        response = requests.get(url)
        data = response.json()

        current = data.get('current_weather')
        if not current:
            raise ValueError("API response missing 'current_weather'")

        # Convert API time string to datetime safely
        try:
            time = datetime.fromisoformat(current['time'])
        except Exception:
            time = datetime.utcnow()

        return {
            "temperature": current.get('temperature', 0.0),
            "windspeed": current.get('windspeed', 0.0),
            "condition": str(current.get('weathercode', 'clear')),
            "time": time
        }
    
    def get_weather_history(self, city: str, months: int = 6):
        records = self.repository.get_weather_history(city, months)
        return [WeatherSchema.from_orm(record) for record in records]
