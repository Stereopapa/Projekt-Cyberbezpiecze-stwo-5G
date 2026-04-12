from contextlib import AbstractContextManager
from typing import Callable, List

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.app.shared.contracts import AuthEvent
from src.adapters.event_store.models import Event


class EventsRepository:
    def __init__(
        self, get_session: Callable[[], AbstractContextManager[Session]]
    ):
        self.get_session = get_session

    async def save(self, event: AuthEvent) -> None:
        with self.get_session() as session:
            session.add(Event.from_domain(event))

    async def get_user_events(self, user_id: int) -> list[AuthEvent]:
        with self.get_session() as session:
            query = session.query(Event).where(Event.user_id == user_id)
            rows = session.execute(query).scalars().all()
            return [row.to_domain() for row in rows]
