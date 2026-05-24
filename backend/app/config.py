from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://postgres:postgres@localhost:5432/people_db"
    external_api_url: str = "https://api.randomdatatools.ru/"
    startup_load_count: int = 1000
    api_max_per_request: int = 100
    api_rate_limit_seconds: float = 1.1


settings = Settings()
