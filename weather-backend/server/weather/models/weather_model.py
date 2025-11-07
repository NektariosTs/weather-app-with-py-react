from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base

#SQLAlchemy Base for ORM

Base = declarative_base()

class Weather(Base):
   #ORM table for saving weather data
   #We use datetime UTC for time fields

    __tablename__ = 'weather'

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String(100), index=True, nullable=False)
    temperature = Column(Float, nullable=False)
    windspeed = Column(Float, nullable=False)
    condition = Column(String(50), nullable=False)
    time = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)