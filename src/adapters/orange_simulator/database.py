import pathlib
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String

# 1. Bezpieczna, absolutna ścieżka do pliku niezależna od miejsca uruchomienia
BASE_DIR = pathlib.Path(__file__).resolve().parent
DATABASE_URL = f"sqlite+aiosqlite:///{BASE_DIR}/mock_data.db"

engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

# 2. Nowoczesna definicja bazy w SQLAlchemy 2.0 (przyjazna dla Mypy)
class Base(DeclarativeBase):
    pass

class SimCard(Base):
    __tablename__ = "sim_cards"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    phone_number: Mapped[str] = mapped_column(String, unique=True, index=True)
    is_swapped: Mapped[bool] = mapped_column(default=False)

# 3. Dodane typowanie zwrotne (-> None)
async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
