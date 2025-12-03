from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore", env_file=".env", env_file_encoding="utf-8")

    JWT_ALGORITHM: str = "HS256"
    JWT_SECRET: str = "ORYONAPISECRETKEY"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    AUTH_PROJECT_NAME: str = "Oryon Api_Auth"
    AUTH_API_VERSION: str = "0.0.0"
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    JWT_REFRESH_SECRET: str = "ORYONAPI_REFRESH_SECRET_KEY"



settings = Settings()

