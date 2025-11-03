from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from server.weather.repository.weather_repository import WeatherRepository
from server.weather.service.weather_service import WeatherService
from server.database import get_db
from sqlalchemy.orm import Session

def fetch_weather_task():
    try:
        # Get a database session
        db: Session = next(get_db())
        # Initialize repository and service
        repository = WeatherRepository(db)
        service = WeatherService(repository)
        # Fetch and store weather data for a predefined city
        service.get_weather("Athens")
        print(f"[{datetime.utcnow()}] Weather data fetched and stored successfully.")
    except Exception as e:
        print(f"[{datetime.utcnow()}] Error fetching weather data: {e}")

scheduler = BackgroundScheduler()
# Schedule the task to run every 12 hours
scheduler.add_job(fetch_weather_task, "interval", hours=12, next_run_time=datetime.utcnow())

scheduler.start()

print("Scheduler started, weather fetching task scheduled every 12 hours.")
