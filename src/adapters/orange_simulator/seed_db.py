import asyncio
import random
from datetime import UTC, datetime, timedelta

from sqlalchemy import text

from src.adapters.orange_simulator.database import (
    AsyncSessionLocal,
    SimCard,
    init_db,
)


async def seed_database(num_records: int = 1000) -> None:
    await init_db()

    async with AsyncSessionLocal() as session:
        print(f"Rozpoczynam generowanie {num_records} testowych numerów...")

        await session.execute(text("DELETE FROM sim_cards"))

        unique_numbers: set[str] = set()
        while len(unique_numbers) < num_records:
            unique_numbers.add(f"+48{random.randint(500000000, 899999999)}")

        for phone in unique_numbers:
            is_swapped: bool = random.random() < 0.15
            last_change: datetime | None = None
            if is_swapped:
                hours_ago = random.randint(1, 24 * 7)
                last_change = datetime.now(UTC) - timedelta(hours=hours_ago)
            new_sim = SimCard(
                phone_number=phone,
                is_swapped=is_swapped,
                last_sim_change=last_change,
            )
            session.add(new_sim)

        await session.commit()
        print("Gotowe! Plik mock_data.db jest pełny numerów.")


if __name__ == "__main__":
    asyncio.run(seed_database())
