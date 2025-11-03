from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class WeatherSchema(BaseModel):
    city: str
    temperature: float
    windspeed: Optional[float] = None
    condition: Optional[str] = None
    time: datetime

    model_config = {
        "from_attributes": True  
    }