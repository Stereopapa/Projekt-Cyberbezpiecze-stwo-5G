from collections.abc import AsyncGenerator
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from src.adapters.orange_simulator.adapter import OrangeSimulatorAdapter
from src.adapters.orange_simulator.database import (
    DEFAULT_DATABASE_URL,
    add_number,
    init_db,
    rebind_engine,
)


@pytest.fixture
async def isolated_orange_sim_db(
    tmp_path: Path,
) -> AsyncGenerator[None, None]:
    db_file = tmp_path / "orange_sim_test.sqlite3"
    url = f"sqlite+aiosqlite:///{db_file}"
    await rebind_engine(url)
    await init_db()
    yield
    await rebind_engine(DEFAULT_DATABASE_URL)


@pytest.mark.usefixtures("isolated_orange_sim_db")
class TestOrangeSimulatorAdapter:
    async def test_unknown_number_safe_profile(self) -> None:
        adapter = OrangeSimulatorAdapter()
        phone = "+48999888777"
        date_str = await adapter.retrieve_sim_swap_date(phone)
        assert date_str.startswith("1970-01-01")
        assert await adapter.check_phone_sim_swap(phone, max_age=24) is False

    async def test_add_number_sets_retrieve_and_recent_check(self) -> None:
        adapter = OrangeSimulatorAdapter()
        phone = "+48111222333"
        when = datetime.now(UTC) - timedelta(days=1)
        await add_number(phone, when)

        got = await adapter.retrieve_sim_swap_date(phone)
        assert datetime.fromisoformat(got.replace("Z", "+00:00")) == when

        max_age_hours = 7 * 24
        assert await adapter.check_phone_sim_swap(phone, max_age_hours) is True

    async def test_add_number_old_swap_outside_max_age(self) -> None:
        adapter = OrangeSimulatorAdapter()
        phone = "+48222333444"
        when = datetime.now(UTC) - timedelta(days=30)
        await add_number(phone, when)

        max_age_hours = 7 * 24
        assert (
            await adapter.check_phone_sim_swap(phone, max_age_hours) is False
        )

    async def test_add_number_updates_existing_row(self) -> None:
        adapter = OrangeSimulatorAdapter()
        phone = "+48333444555"
        await add_number(phone, datetime.now(UTC) - timedelta(days=20))
        newer = datetime.now(UTC) - timedelta(hours=12)
        await add_number(phone, newer)

        got = await adapter.retrieve_sim_swap_date(phone)
        assert datetime.fromisoformat(got.replace("Z", "+00:00")) == newer
