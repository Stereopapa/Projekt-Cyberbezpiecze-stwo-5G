from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class Settings(BaseSettings):
    postgres_user: str
    postgres_password: str
    postgres_db: str
    client_secret: str
    authorization_header: str
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8"
    )


settings: Settings = Settings()
