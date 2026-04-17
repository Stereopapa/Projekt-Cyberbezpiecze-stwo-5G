from contextlib import AbstractAsyncContextManager
from typing import Callable

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.shared.contracts import AuthEvent
from src.adapters.event_store.models import Event


class EventsRepository:
    def __init__(
        self,
        get_session: Callable[[], AbstractAsyncContextManager[AsyncSession]],
    ):
        self.get_session = get_session

    async def save(self, event: AuthEvent) -> None:
        async with self.get_session() as session:
            session.add(Event.from_domain(event))

    async def get_user_events(self, user_id: int) -> list[AuthEvent]:
        async with self.get_session() as session:
            query = select(Event).where(Event.user_id == user_id)
            res = await session.execute(query)
            rows = res.scalars().all()
            return [row.to_domain() for row in rows]
