from contextlib import asynccontextmanager
from typing import AsyncGenerator


from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    AsyncSession,
    create_async_engine,
)

from src.adapters.event_store.base import Base
from src.app.ports.event_store import EventStorePort
from src.app.shared.contracts import AuthEvent
from src.adapters.event_store.repositories.events import EventsRepository


class LocalEventStoreAdapter(EventStorePort):
    def __init__(self, url: str):
        self._engine = create_async_engine(url)
        self._session_factory = async_sessionmaker(
            bind=self._engine, autoflush=False
        )
        self._events = EventsRepository(self.get_session)

    async def init_models(self) -> None:
        async with self._engine.begin() as conn:
            await conn.run_sync(lambda c: Base.metadata.create_all(bind=c))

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

    async def save_event(self, event: AuthEvent) -> None:
        await self._events.save(event)
