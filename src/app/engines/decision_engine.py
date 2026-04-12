from datetime import UTC, datetime, timedelta

from src.app.shared.contracts import Decision, FeatureSet

# Ostatnia zmiana karty SIM uznawana za „świeżą” (obrona w głąb, gdyby check był False).
_RECENT_SIM_CHANGE_WINDOW: timedelta = timedelta(days=14)


class DecisionEngine:
    async def evaluate(self, features: FeatureSet) -> Decision:
        if features.sim_swap_reported:
            return Decision(res="Deny", trust_score=0.0)

        last: datetime = features.last_swap_date
        if last.tzinfo is None:
            last = last.replace(tzinfo=UTC)
        now: datetime = datetime.now(UTC)
        if last > now - _RECENT_SIM_CHANGE_WINDOW:
            return Decision(res="Deny", trust_score=0.15)

        return Decision(res="Allow", trust_score=0.95)
