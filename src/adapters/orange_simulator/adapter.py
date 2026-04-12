from __future__ import annotations

from datetime import UTC, datetime, timedelta

from sqlalchemy import select

from src.adapters.orange_simulator.database import AsyncSessionLocal, SimCard
from src.app.ports.orange_port import OrangeCamaraPort

# Ostatnia zmiana SIM dla numeru spoza bazy — bezpieczny, stabilny profil.
_LAST_CHANGE_UNKNOWN_NUMBER: datetime = datetime(1970, 1, 1, tzinfo=UTC)
# Numer w bazie bez flagi swap — symulacja „ostatnia zmiana dawno temu”.
_LAST_CHANGE_NOT_SWAPPED: datetime = datetime(2000, 1, 1, tzinfo=UTC)


class OrangeSimulatorAdapter(OrangeCamaraPort):
    """Adapter CAMARA oparty na lokalnym SQLite (`mock_data.db`).

    Nieznanego numeru nie traktujemy jako błąd: zwracamy profil bez swapu,
    zgodnie z kontraktem portu (zwykłe typy zwracane, bez wyjątków).
    """

    async def check_phone_sim_swap(
        self, phone_number: str, max_age: int
    ) -> bool:
        _ = max_age  # Playground: brak kolumny czasu; w przyszłości można filtrować.
        async with AsyncSessionLocal() as session:
            stmt = select(SimCard).where(SimCard.phone_number == phone_number)
            result = await session.execute(stmt)
            row: SimCard | None = result.scalar_one_or_none()
            if row is None:
                return False
            return row.is_swapped

    async def retrieve_sim_swap_date(self, phone_number: str) -> str:
        async with AsyncSessionLocal() as session:
            stmt = select(SimCard).where(SimCard.phone_number == phone_number)
            result = await session.execute(stmt)
            row: SimCard | None = result.scalar_one_or_none()
            if row is None:
                return _LAST_CHANGE_UNKNOWN_NUMBER.isoformat()
            if not row.is_swapped:
                return _LAST_CHANGE_NOT_SWAPPED.isoformat()
            recent: datetime = datetime.now(UTC) - timedelta(days=1)
            return recent.isoformat()
