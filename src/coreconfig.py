from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_port: int = 8000
    faker_locale: str = "en_US"
    log_level: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()