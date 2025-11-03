#!/bin/bash
#This script starts the application
echo "Starting the application..."
source venv/Scripts/activate

echo "Starts the FastAPI server"
uvicorn main:app --reload