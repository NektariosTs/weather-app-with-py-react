from fastapi import APIRouter, Depends, HTTPException
from typing import List
from server.weather.dtos.weather_dto import WeatherDTO
from server.weather.service.weather_service import WeatherService
from server.weather.repository.weather_repository import WeatherRepository
from server.database import get_async_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/weather", tags=["weather"])

@router.get("/", response_model=WeatherDTO)
async def get_weather(
    city: str = "Athens",
    db: AsyncSession = Depends(get_async_db)
):
    repository = WeatherRepository(db)
    service = WeatherService(repository)
    latest = await service.get_weather(city)
    if latest is None:
        raise HTTPException(status_code=404, detail=f"No weather data for {city}")
    return latest

@router.get("/history", response_model=List[WeatherDTO])
async def get_weather_history(
    city: str = "Athens",
    months: int = 6,
    db: AsyncSession = Depends(get_async_db)
):
    repository = WeatherRepository(db)
    service = WeatherService(repository)
    history = await service.get_weather_history(city, months)
    if not history:
        raise HTTPException(status_code=404, detail=f"No weather history for {city}")
    return history


# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from typing import List
# from server.weather.service.weather_service import WeatherService
# from server.weather.repository.weather_repository import WeatherRepository
# from server.weather.schemas.weather_schema import WeatherSchema
# from server.database import get_db

# router = APIRouter(prefix="/weather", tags=["weather"])

# def get_weather_service(db: Session = Depends(get_db)): # Dependency Injection 
#     repository = WeatherRepository(db)
#     service = WeatherService(repository)
#     return service

# @router.get("/", response_model=WeatherSchema)# dtos
# def get_weather(service: WeatherService = Depends(get_weather_service)):
#     city = "Athens"
#     try:
#         return service.get_weather(city)
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @router.get("/history", response_model=List[WeatherSchema])#dtos
# def get_weather_history(city: str = "Athens", months: int = 6, service: WeatherService = Depends(get_weather_service)):
#     try:
#         return service.get_weather_history(city, months)
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
