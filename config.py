from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "CTOS ONE API"
    environment: str = "development"
    database_url: str = "sqlite:///./ctos.db"
    model_config = SettingsConfigDict(env_prefix="CTOS_", env_file=".env", extra="ignore")

settings = Settings()
