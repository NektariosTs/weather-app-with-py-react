from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from server.weather.endpoints.weather import router as weather_router  
import tasks.scheduler  #Ensure the scheduler is started

app = FastAPI()

origins = ["http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(weather_router)


