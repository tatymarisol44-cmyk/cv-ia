"""Configuración de proceso. No se leen secretos ni se cargan ficheros del usuario."""

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    environment: str = "development"
    cors_origins: tuple[str, ...] = ("http://localhost:5173", "http://127.0.0.1:5173")
    version: str = "0.1.0"


def get_settings() -> Settings:
    origins = tuple(
        item.strip()
        for item in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
        if item.strip()
    )
    return Settings(environment=os.getenv("APP_ENV", "development"), cors_origins=origins)
