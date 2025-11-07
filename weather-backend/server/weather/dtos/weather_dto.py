from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class WeatherDTO(BaseModel):
    city: str
    temperature: float
    windspeed: float
    condition: str
    time: datetime
    

    model_config = {
        "from_attributes": True
    }
