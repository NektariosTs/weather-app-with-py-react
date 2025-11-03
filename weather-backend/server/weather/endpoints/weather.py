from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from server.weather.service.weather_service import WeatherService
from server.weather.repository.weather_repository import WeatherRepository
from server.weather.schemas.weather_schema import WeatherSchema
from server.database import get_db

router = APIRouter(prefix="/weather", tags=["weather"])

def get_weather_service(db: Session = Depends(get_db)):
    repository = WeatherRepository(db)
    service = WeatherService(repository)
    return service

@router.get("/", response_model=WeatherSchema)
def get_weather(service: WeatherService = Depends(get_weather_service)):
    city = "Athens"
    try:
        return service.get_weather(city)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history", response_model=List[WeatherSchema])
def get_weather_history(city: str = "Athens", months: int = 6, service: WeatherService = Depends(get_weather_service)):
    try:
        return service.get_weather_history(city, months)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
