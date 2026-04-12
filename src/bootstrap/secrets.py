from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import computed_field


class Settings(BaseSettings):
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str = "db"
    postgres_port: int = 5432

    # orange
    client_secret: str
    authorization_header: str

    # event store db
    event_store_postgres_user: str
    event_store_postgres_password: str
    event_store_postgres_db: str
    event_store_postgres_host: str = "event_store_db"
    event_store_postgres_port: int = 5432

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def event_store_database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.event_store_postgres_user}:{self.event_store_postgres_password}"
            f"@{self.event_store_postgres_host}:{self.event_store_postgres_port}/{self.event_store_postgres_db}"
        )

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8"
    )


settings: Settings = Settings()
