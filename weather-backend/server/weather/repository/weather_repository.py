# server/weather/repository/weather_repository.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime, timedelta, timezone
from server.weather.models.weather_model import Weather
import logging

class WeatherRepository:
    def __init__(self, db: AsyncSession):
        self.db = db  # πρέπει να είναι απευθείας AsyncSession

    async def get_latest_weather(self, city: str) -> Weather | None:
        try:
            result = await self.db.execute(
                select(Weather)
                .where(Weather.city == city)
                .order_by(Weather.time.desc())
                .limit(1)
            )
            return result.scalars().first()
        except Exception as e:
            logging.error(f"Error fetching latest weather: {e}")
            return None

    async def add_weather(self, city: str, temperature: float, windspeed: float, condition: str, time: datetime) -> Weather:
        try:
            # κάνουμε το datetime naive UTC
            if time.tzinfo is None:
                time = time.replace(tzinfo=timezone.utc)
            else:
                time = time.astimezone(timezone.utc)

            weather = Weather(
                city=city,
                temperature=temperature,
                windspeed=windspeed,
                condition=condition,
                time=time,
                created_at=datetime.utcnow()
            )

            self.db.add(weather)
            await self.db.commit()
            await self.db.refresh(weather)
            return weather

        except Exception as e:
            logging.error(f"Error adding weather: {e}")
            await self.db.rollback()
            raise

    async def get_weather_history(self, city: str, months: int = 6) -> list[Weather]:
        cutoff_date = datetime.now(tz=timezone.utc) - timedelta(days=30 * months)
        try:
            result = await self.db.execute(
                select(Weather)
                .where(Weather.city == city)
                .where(Weather.time >= cutoff_date)
                .order_by(Weather.time.desc())
            )
            return result.scalars().all()
        except Exception as e:
            logging.error(f"Error fetching weather history: {e}")
            return []




# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy.future import select
# from datetime import datetime, timedelta, timezone
# from server.weather.models.weather_model import Weather
# from server.weather.schemas.weather_schema import WeatherSchema
# import logging

# class WeatherRepository:
#     def __init__(self, db: AsyncSession):
#         self.db = db

#     async def get_latest_weather(self, city: str) -> Weather | None:
#     # Fetch the latest weather data for a specific city
#     #return orm object or none
#     #knows nothing about schema or dto
#         try:
#             result = await self.db.execute(
#                 select(Weather)
#                 .where(Weather.city == city)
#                 .order_by(Weather.time.desc())
#                 .limit(1)
#         )
#             return result.scalars().first()#scalars what is it
#         except Exception as e:
#             logging.error(f"Error fetching latest weather: {e}")
#         return None
    
#     async def add_weather(self, city: str, temperature: float, windspeed: float, condition: str, time: datetime) -> Weather:

#     #create ORM object and save it to db
#     #do not mapping to schema here or dto
#        weather = Weather(
#            city=city,
#            temperature=temperature,
#            windspeed=windspeed,
#            condition=condition,
#            time=time
#     )
#        try:
#            self.db.add(weather)
#            await self.db.commit()
#            await self.db.refresh(weather)
#            return weather#return orm
#        except Exception as e:
#         logging.error(f"Error adding weather: {e}")
#         await self.db.rollback()
#         raise

#     async def get_weather_history(self, city: str, months: int = 6) -> list[Weather]:
#         # UTC-safe datetime
#         cutoff_date = datetime.now(tz=timezone.utc) - timedelta(days=30 * months)
        
#         try:
#             # execute async query
#             result = await self.db.execute(
#                 select(Weather)
#                 .where(Weather.city == city)
#                 .where(Weather.time >= cutoff_date)
#                 .order_by(Weather.time.desc())
#             )

#             return result.scalars().all()
#             # convert ORM -> Schema
#             # return [WeatherSchema.model_validate(record) for record in orm_records]

#         except Exception as e:
#             logging.error(f"Error fetching weather history: {e}")
#             return []




# from sqlalchemy.orm import Session
# from datetime import datetime, timedelta
# from server.weather.models.weather_model import Weather 

# class WeatherRepository:
#     def __init__(self, db: Session):#allagh async sessions
#         self.db = db

#     def get_latest_weather(self, city: str) -> Weather | None: # async prepei, error handling epistrefei schema oxi pinaka
#         return (
#             self.db.query(Weather)
#             .filter(Weather.city == city)
#             .order_by(Weather.time.desc())
#             .first()
#         )

#     def add_weather(self, city: str, temperature: float, windspeed: float, condition: str, time: datetime) -> Weather:
#         if not isinstance(time, datetime):
#             raise ValueError("time must be a datetime object")
#         weather = Weather(
#             city=city,
#             temperature=temperature,
#             windspeed=windspeed,
#             condition=condition,
#             time=time
#         )
#         self.db.add(weather)
#         self.db.commit()
#         self.db.refresh(weather)
#         return weather
    
#     def get_weather_history(self, city: str, months: int = 6):
#         cutoff_date = datetime.utcnow() - timedelta(days=30 * months)
#         return (
#             self.db.query(Weather)
#             .filter(Weather.city == city)
#             .filter(Weather.time >= cutoff_date)
#             .order_by(Weather.time.desc())
#             .all()
#         )
