from datetime import datetime

from src.app.ports.orange_port import OrangeCamaraPort
from src.app.shared.contracts import AuthContext, FeatureSet


class FeatureEngine:
    def __init__(self, orange: OrangeCamaraPort):
        self.orange = orange

    async def get_camara_features(self, ctx: AuthContext) -> FeatureSet:

    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        sim_swap_str: str = await self.orange.retrieve_sim_swap_date(
            ctx.phone_number
        )
        sim_swap_date: datetime = datetime.fromisoformat(sim_swap_str)
        return FeatureSet(last_sim_swap_date=int(sim_swap_date.timestamp()))
