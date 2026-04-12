import asyncio
import random
from sqlalchemy import text

# 1. Poprawny import absolutny z głównego katalogu
from src.adapters.orange_simulator.database import AsyncSessionLocal, SimCard, init_db

# 2. Dodane typowanie: wejście (int) i wyjście (None)
async def seed_database(num_records: int = 1000) -> None:
    await init_db()

    async with AsyncSessionLocal() as session:
        print(f"Rozpoczynam generowanie {num_records} testowych numerów...")

        # 3. Idempotencja: czyścimy tabelę przed nowym generowaniem, aby uniknąć konfliktów
        await session.execute(text("DELETE FROM sim_cards"))

        # 4. Dodane typowanie zmiennej (set[str])
        unique_numbers: set[str] = set()
        while len(unique_numbers) < num_records:
            unique_numbers.add(f"+48{random.randint(500000000, 899999999)}")

        for phone in unique_numbers:
            is_swapped: bool = random.random() < 0.15
            new_sim = SimCard(
                phone_number=phone,
                is_swapped=is_swapped
            )
            session.add(new_sim)

        await session.commit()
        # 5. Poprawiona polszczyzna!
        print("Gotowe! Plik mock_data.db jest pełny numerów.")

if __name__ == "__main__":
    asyncio.run(seed_database())
