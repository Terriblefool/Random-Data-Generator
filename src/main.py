import logging

from fastapi import FastAPI

from src.apiv1routes import router
from src.coreconfig import settings

logging.basicConfig(level=settings.log_level)

app = FastAPI(
    title="Генератор случайных данных",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "service": "Random Data Generator API",
        "docs": "/docs",
        "health": "/api/v1/health"
    }

app.include_router(router, prefix="/api/v1")
