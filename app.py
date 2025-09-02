import os
from pydantic import BaseSettings

class Settings(BaseSettings):
OPENAI_API_KEY: str | None = None
MAX_UPLOAD_MB: int = 10
TEMP_DIR: str = "./tmp"

class Config:
env_file = ".env"

settings = Settings()
