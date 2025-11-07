from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from server.weather.endpoints.weather import router as weather_router
import tasks.scheduler  # αν χρειάζεσαι scheduler

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(weather_router)
