from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Google
    google_api_key: str = ""
    google_place_id: str = ""

    # Anthropic
    anthropic_api_key: str = ""

    # Email / SMTP
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    notify_email: str = ""

    # App
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    poll_interval_minutes: int = 30
    database_url: str = "sqlite+aiosqlite:///reviews.db"
    business_name: str = "My Business"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
