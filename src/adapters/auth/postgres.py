from typing import Optional
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    AsyncSession, 
    create_async_engine,
)

from src.app.ports.auth_port import APIKeyValidatorPort
from src.adapters.event_store.repositories.companies import CompaniesRepository

class PostgresAPIKeyValidator(APIKeyValidatorPort):

    def __init__(self, url: str):
        self._engine = create_async_engine(url)
        self._session_factory = async_sessionmaker(
            bind=self._engine,
            autoflush=False,
        )
        self._companies = CompaniesRepository(self.get_session) 

    @asynccontextmanager
    async def get_session(self) -> AsyncGenerator[AsyncSession, None]:
        session = self._session_factory()
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

    async def validate(self, api_key: str) -> Optional[int]:
        company = await self._companies.get_by_api_key(api_key)
        
        if not company:
            return None
        
        return company.id