from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator
import secrets

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str
    app_secret_key: str
    csrf_secret_key: str
    cookie_secure: bool = False
    cors_origins: str = "http://localhost:3000"
    session_ttl_hours: int = 12
    login_rate_limit: int = 8

    @field_validator("app_secret_key", "csrf_secret_key")
    @classmethod
    def strong_secret(cls, value: str):
        if len(value) < 32 or value.startswith("CHANGE_ME"):
            raise ValueError("Set a unique secret of at least 32 characters in .env")
        return value

settings = Settings()
