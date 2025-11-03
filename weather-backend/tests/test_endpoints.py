from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_weather_endpoint():
    response = client.get("/weather?city=Athens")
    assert response.status_code == 200
    data = response.json()
    assert "city" in data
    assert "temperature" in data
