from datetime import UTC, datetime

from src.app.shared.contracts import AuthEvent, Decision, FeatureSet, Verdict


async def test_db_event_post() -> None:
    from src.adapters.event_store.local_pg import LocalEventStoreAdapter
    from src.bootstrap.secrets import get_settings

    event_store = LocalEventStoreAdapter(get_settings().event_store.url)
    await event_store.init_models()
    now = datetime.now(UTC)
    event = AuthEvent(
        user_id=0,
        company_id=0,
        decision=Decision(verdict=Verdict.ALLOW, trust_score=0.0),
        feature_set=FeatureSet(
            last_sim_swap_date=int(now.timestamp()),
        ),
    )

    await event_store.save_event(event)
    user_events: list[AuthEvent] = await event_store._events.get_user_events(0)
    assert user_events[-1] == event
