from contextlib import contextmanager
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from src.adapters.event_store.base import Base
from src.app.ports.event_store import EventStorePort
from src.app.shared.contracts import AuthEvent
from src.adapters.event_store.repositories.events import EventsRepository


class EventStoreAdapter(EventStorePort):
    def __init__(self, url: str):
        engine = create_engine(url)
        self._session_factory = sessionmaker(bind=engine, autoflush=False)
        self._events = EventsRepository(self.get_session)
        Base.metadata.create_all(bind=engine)

    @contextmanager
    def get_session(self) -> Generator[Session, None, None]:
        session = self._session_factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    async def save_event(self, event: AuthEvent) -> None:
        await self._events.save(event)
