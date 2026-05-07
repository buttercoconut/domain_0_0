# config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://user:password@db:5432/network_db"
    KAFKA_BOOTSTRAP_SERVERS: str = "kafka:9092"
    PROMETHEUS_PORT: int = 8001

settings = Settings()
