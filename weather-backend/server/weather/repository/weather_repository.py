from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from server.weather.models.weather_model import Weather 

class WeatherRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_latest_weather(self, city: str) -> Weather | None:
        return (
            self.db.query(Weather)
            .filter(Weather.city == city)
            .order_by(Weather.time.desc())
            .first()
        )

    def add_weather(self, city: str, temperature: float, windspeed: float, condition: str, time: datetime) -> Weather:
        if not isinstance(time, datetime):
            raise ValueError("time must be a datetime object")
        weather = Weather(
            city=city,
            temperature=temperature,
            windspeed=windspeed,
            condition=condition,
            time=time
        )
        self.db.add(weather)
        self.db.commit()
        self.db.refresh(weather)
        return weather
    
    def get_weather_history(self, city: str, months: int = 6):
        cutoff_date = datetime.utcnow() - timedelta(days=30 * months)
        return (
            self.db.query(Weather)
            .filter(Weather.city == city)
            .filter(Weather.time >= cutoff_date)
            .order_by(Weather.time.desc())
            .all()
        )
