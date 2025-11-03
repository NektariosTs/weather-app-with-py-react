from server.weather.service.weather_service import WeatherService
from server.weather.repository.weather_repository import WeatherRepository
from server.weather.schemas.weather_schema import WeatherSchema
from datetime import datetime

def test_get_weather_returns_dto(db):
    repo = WeatherRepository(db)
    service = WeatherService(repo)
    now = datetime.utcnow()
    repo.add_weather("Athens", 22.0, 3.0, "sunny", now)

    dto = service.get_weather("Athens")
    assert isinstance(dto, WeatherSchema)
    assert dto.city == "Athens"
