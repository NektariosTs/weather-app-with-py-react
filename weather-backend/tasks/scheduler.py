from server.weather.repository.weather_repository import WeatherRepository
from server.weather.service.weather_service import WeatherService
from server.weather.models.weather_model import Weather
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import asyncio
import logging
import httpx

DATABASE_URL = "postgresql+asyncpg://nekt:12345@db:5432/weather"
engine = create_async_engine(DATABASE_URL, echo=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def fetch_weather_task():
    async with async_session() as session:  # <- ΣΩΣΤΟ session
        repo = WeatherRepository(session)
        service = WeatherService(repo)

        try:
            # Παράδειγμα: πάρε δεδομένα από open-meteo
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    "https://api.open-meteo.com/v1/forecast?latitude=37.9838&longitude=23.7275&current_weather=true"
                )
                data = response.json()["current_weather"]

            # Κάνε add στο DB
            await service.repository.add_weather(
                city="Athens",
                temperature=data["temperature"],
                windspeed=data["windspeed"],
                condition=str(data.get("weathercode", "unknown")),
                time=datetime.utcnow()
            )

            logging.info("Weather data added successfully.")

        except Exception as e:
            logging.error(f"Error fetching or saving weather data: {e}")

# Για να τρέξεις χειροκίνητα
# asyncio.run(fetch_weather_task())
