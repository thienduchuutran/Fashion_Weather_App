from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # App
    app_name: str = "K-Fashion Weather App"
    app_version: str = "0.1.0"
    debug: bool = False
    environment: str = "development"

    # Database
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/postgres"

    # External APIs
    open_meteo_base_url: str = "https://api.open-meteo.com/v1"

    # Firebase / FCM
    fcm_server_key: str = ""

    # Cloudflare R2
    r2_account_id: str = ""
    r2_access_key_id: str = ""
    r2_secret_access_key: str = ""
    r2_bucket_name: str = ""
    r2_public_url: str = ""

    # ML
    fashion_clip_model_name: str = "patrickjohncyh/fashion-clip"
    ml_enabled: bool = False

    # Scoring weights
    weather_weight: float = 0.6
    trend_weight: float = 0.4

    # Cache
    weather_cache_ttl_seconds: int = 3600

    # Workers
    notification_send_hour_utc: int = 22
    notification_send_minute_utc: int = 0


@lru_cache
def get_settings() -> Settings:
    return Settings()
