import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from server.weather.models.weather_model import Base, Weather
from server.weather.repository.weather_repository import WeatherRepository
from datetime import datetime, timedelta

# Στήνουμε in-memory SQLite για testing
engine = create_engine("sqlite:///:memory:")
TestingSessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

@pytest.fixture()
def db():
    session = TestingSessionLocal()
    yield session
    session.close()

def test_add_and_get_weather(db):
    repo = WeatherRepository(db)
    now = datetime.utcnow()
    repo.add_weather("Athens", 25.0, 3.5, "sunny", now)

    latest = repo.get_latest_weather("Athens")
    assert latest.city == "Athens"
    assert latest.temperature == 25.0

def test_get_weather_history(db):
    repo = WeatherRepository(db)
    now = datetime.utcnow()
    for i in range(3):
        repo.add_weather("Athens", 20 + i, 2.0 + i, "sunny", now - timedelta(days=i*30))
    history = repo.get_weather_history("Athens", months=6)
    assert len(history) == 3
