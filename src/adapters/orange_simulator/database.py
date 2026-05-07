import pathlib
from datetime import UTC, datetime

from sqlalchemy import DateTime, String, inspect, select, text
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# Bezpieczna ścieżka do pliku niezależna od CWD
BASE_DIR = pathlib.Path(__file__).resolve().parent
DEFAULT_DATABASE_URL = f"sqlite+aiosqlite:///{BASE_DIR}/mock_data.db"

engine: AsyncEngine = create_async_engine(DEFAULT_DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class SimCard(Base):
    __tablename__ = "sim_cards"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    phone_number: Mapped[str] = mapped_column(String, unique=True, index=True)
    is_swapped: Mapped[bool] = mapped_column(default=False)
    last_sim_change: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )


async def rebind_engine(url: str) -> None:
    """Przełącza silnik SQLite (np. na plik tymczasowy w testach)."""
    global engine, AsyncSessionLocal
    await engine.dispose()
    engine = create_async_engine(url, echo=False)
    AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


def _ensure_sim_cards_schema(connection: Connection) -> None:
    """Dodaje brakujące kolumny (create_all nie alteruje istniejących tabel)."""
    inspector = inspect(connection)
    if not inspector.has_table("sim_cards"):
        return
    col_names = {c["name"] for c in inspector.get_columns("sim_cards")}
    if "last_sim_change" not in col_names:
        connection.execute(
            text("ALTER TABLE sim_cards ADD COLUMN last_sim_change DATETIME")
        )


def _create_schema(connection: Connection) -> None:
    Base.metadata.create_all(connection)
    _ensure_sim_cards_schema(connection)


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(_create_schema)


async def add_number(number: str, sim_swap_date: datetime) -> None:
    """Wstawia lub aktualizuje numer z konkretną datą zmiany SIM (testy / setup)."""
    when = (
        sim_swap_date
        if sim_swap_date.tzinfo is not None
        else sim_swap_date.replace(tzinfo=UTC)
    )
    async with AsyncSessionLocal() as session:
        stmt = select(SimCard).where(SimCard.phone_number == number)
        result = await session.execute(stmt)
        row: SimCard | None = result.scalar_one_or_none()
        if row is None:
            session.add(
                SimCard(
                    phone_number=number,
                    is_swapped=True,
                    last_sim_change=when,
                )
            )
        else:
            row.last_sim_change = when
            row.is_swapped = True
        await session.commit()
