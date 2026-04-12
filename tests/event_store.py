import asyncio
from datetime import datetime

import pytest


from src.app.shared.contracts import AuthEvent, Decision, FeatureSet


async def test_db_event_post() -> None:
    from src.adapters.event_store.local_pg import EventStoreAdapter
    from src.bootstrap.secrets import settings

    event_store = EventStoreAdapter(settings.event_store_database_url)
    event = AuthEvent(
        user_id=0,
        client_id=0,
        decision=Decision(res="Allow", trust_score=0.0),
        feature_set=FeatureSet(
            last_swape_date=int(datetime.now().timestamp())
        ),
    )

    await event_store.save_event(event)
    user_events: list[AuthEvent] = await event_store._events.get_user_events(0)
    assert len(user_events) == 1
    assert user_events[0] == event
