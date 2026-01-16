from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    cors_origins: str = "http://localhost:5173"
    update_interval: int = 2

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
