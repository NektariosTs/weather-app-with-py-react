from typing import AsyncGenerator
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from server.weather.repository.weather_repository import WeatherRepository
from server.weather.service.weather_service import WeatherService
from server.database import get_async_db


def get_weather_repository(
    db: AsyncSession = Depends(get_async_db)
) -> WeatherRepository:
    """Return a repository instance with a DB session."""
    return WeatherRepository(db)


def get_weather_service(
    db: AsyncSession = Depends(get_async_db)
) -> WeatherService:
    """Return a service instance with a repository."""
    repository = get_weather_repository(db)
    return WeatherService(repository)


# Router-ready service
def get_weather_service_for_router(
    service: WeatherService = Depends(get_weather_service)
) -> WeatherService:
    return service

