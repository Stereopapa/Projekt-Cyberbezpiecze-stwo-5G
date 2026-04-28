from pydantic import Field
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str
    postgres_port: int

    @property
    def url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    model_config = SettingsConfigDict(extra="ignore")


class Settings(BaseSettings):
    # orange
    client_secret: str
    authorization_header: str

    event_store: DatabaseSettings = Field(
        default_factory=lambda: DatabaseSettings(_env_file=".env.event_store")
    )
    company_info: DatabaseSettings = Field(
        default_factory=lambda: DatabaseSettings(
            _env_file=".env.company_info", _env_prefix="COMPANY_INFO_"
        )
    )

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
