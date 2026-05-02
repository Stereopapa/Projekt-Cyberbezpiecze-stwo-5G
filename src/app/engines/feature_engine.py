from datetime import UTC, datetime

from src.app.ports.orange_port import OrangeCamaraPort
from src.app.shared.contracts import AuthContext, FeatureSet


# Okno zgodne z typowym użyciem CAMARA „check” (godziny).
_DEFAULT_SIM_SWAP_MAX_AGE_HOURS: int = 7 * 24


class FeatureEngine:
    def __init__(self, orange: OrangeCamaraPort):
        self.orange = orange

    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        phone: str = ctx.phone_number
        sim_swap_str: str = await self.orange.retrieve_sim_swap_date(phone)
        sim_swap_date: datetime = datetime.fromisoformat(
            sim_swap_str.replace("Z", "+00:00")
        )
        reported: bool = await self.orange.check_phone_sim_swap(
            phone, _DEFAULT_SIM_SWAP_MAX_AGE_HOURS
        )
        sim_swap_utc = (
            sim_swap_date
            if sim_swap_date.tzinfo is not None
            else sim_swap_date.replace(tzinfo=UTC)
        )
        return FeatureSet(
            last_swap_date=sim_swap_utc,
            sim_swap_reported=reported,
            last_sim_swap_date=int(sim_swap_utc.timestamp()),
        )
