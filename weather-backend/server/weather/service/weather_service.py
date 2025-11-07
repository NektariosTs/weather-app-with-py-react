# server/weather/service/weather_service.py
from datetime import datetime, timedelta, timezone
import httpx
import logging
from server.weather.repository.weather_repository import WeatherRepository
from server.weather.schemas.weather_schema import WeatherSchema
from server.weather.dtos.weather_dto import WeatherDTO

# Constants
DEFAULT_LATITUDE = 37.9838
DEFAULT_LONGITUDE = 23.7275
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"
CACHE_DURATION = 60  # minutes

logging.basicConfig(level=logging.INFO)

class WeatherService:
    def __init__(self, repository: WeatherRepository):
        self.repository = repository
        self.cache_duration = timedelta(minutes=CACHE_DURATION)

    async def get_weather(self, city: str) -> WeatherDTO:
        latest = await self.repository.get_latest_weather(city)  # ORM object
        now = datetime.now(timezone.utc)

        if latest and (now - latest.time) < self.cache_duration:
            schema_dict = WeatherSchema.model_validate(latest).model_dump()  # convert to dict
            return WeatherDTO.model_validate(schema_dict)

        # Fetch from API
        weather_data = await self.fetch_weather_from_api(city)
        logging.info(f"Fetched weather data: {weather_data}")

        # Save new data
        saved = await self.repository.add_weather(
            city=city,
            temperature=weather_data['temperature'],
            windspeed=weather_data['windspeed'],
            condition=weather_data['condition'],
            time=weather_data['time']
        )
        schema_dict = WeatherSchema.model_validate(saved).model_dump()
        return WeatherDTO.model_validate(schema_dict)
    
    async def fetch_weather_from_api(self, city: str) -> dict:
        params = {
            "latitude": DEFAULT_LATITUDE,
            "longitude": DEFAULT_LONGITUDE,
            "current_weather": True
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(OPEN_METEO_URL, params=params)
                response.raise_for_status()  # raises exception on 4xx/5xx
                data = response.json()
        except httpx.RequestError as e:
            logging.error(f"Network error: {e}")
            raise
        except httpx.HTTPStatusError as e:
            logging.error(f"HTTP error: {e}")
            raise

        current = data.get('current_weather')
        if not current:
            raise ValueError("API response missing 'current_weather'")
        
        # Convert API time string to aware datetime
        try:
            time = datetime.fromisoformat(current['time']).replace(tzinfo=timezone.utc)
        except Exception:
            time = datetime.now(timezone.utc)

        return {
            "temperature": current.get('temperature', 0.0),
            "windspeed": current.get('windspeed', 0.0),
            "condition": str(current.get('weathercode', 'clear')),
            "time": time
        }
    
    async def get_weather_history(self, city: str, months: int = 6) -> list[WeatherDTO]:
        records = await self.repository.get_weather_history(city, months)
        return [WeatherDTO.model_validate(WeatherSchema.model_validate(r).model_dump()) for r in records]
























# from datetime import datetime, timedelta
# import requests
# from server.weather.repository.weather_repository import WeatherRepository
# from server.weather.schemas.weather_schema import WeatherSchema
# import logging

# logging.basicConfig(level=logging.INFO)

# class WeatherService:
#     def __init__(self, repository: WeatherRepository):
#         self.repository = repository
#         self.cache_duration = timedelta(minutes=60)  # Cache 1 hour

#     def get_weather(self, city: str) -> WeatherSchema:
#         latest = self.repository.get_latest_weather(city)
#         now = datetime.utcnow()#change

#         if latest and isinstance(latest.time, datetime):#change den xreiazetai panta tha einai datetme
#             if (now - latest.time) < self.cache_duration:
#                 return WeatherSchema.from_orm(latest)#change

#         # Fetch from API
#         weather_data = self.fetch_weather_from_api(city)
#         logging.info(f"Fetched weather data: {weather_data}")

#         # Save new data
#         saved = self.repository.add_weather(
#             city=city,
#             temperature=weather_data['temperature'],
#             windspeed=weather_data['windspeed'],
#             condition=weather_data['condition'],
#             time=weather_data['time']
#         )

#         return WeatherSchema.from_orm(saved)

#     def fetch_weather_from_api(self, city: str) -> dict:#async try catch na kanw service_https.
#         lat, lon = 37.9838, 23.7275  # Default Athens prepei na pane sthn vash 
#         url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"#const metavlith na mhn uparxei magic string
#         response = requests.get(url)
#         data = response.json()

#         current = data.get('current_weather')
#         if not current:
#             raise ValueError("API response missing 'current_weather'")

#         # Convert API time string to datetime safely
#         try:
#             time = datetime.fromisoformat(current['time'])
#         except Exception:
#             time = datetime.utcnow()

#         return {
#             "temperature": current.get('temperature', 0.0),
#             "windspeed": current.get('windspeed', 0.0),
#             "condition": str(current.get('weathercode', 'clear')),
#             "time": time
#         }
    
#     def get_weather_history(self, city: str, months: int = 6):
#         records = self.repository.get_weather_history(city, months)
#         return [WeatherSchema.from_orm(record) for record in records]
