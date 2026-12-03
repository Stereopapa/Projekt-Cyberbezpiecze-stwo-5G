from contextlib import AbstractAsyncContextManager
from typing import Callable, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.adapters.event_store.models import Company


class CompaniesRepository:
    def __init__(
        self,
        get_session: Callable[[], AbstractAsyncContextManager[AsyncSession]],
    ):
        self.get_session = get_session

    async def get_by_api_key(self, api_key: str) -> Optional[Company]:
        async with self.get_session() as session:
            query = select(Company).where(Company.api_key == api_key)
            res = await session.execute(query)
            return res.scalar_one_or_none()
