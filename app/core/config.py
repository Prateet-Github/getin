from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Ticket Booking System"
    app_env: str
    port: int = 8000

    postgres_db: str
    postgres_user: str
    postgres_password: str
    db_port: int = 5432
    db_host: str = "localhost"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()