from app.app.models import AuthContext, FeatureSet, SimSwapResult
from app.app.ports.orange_port import OrangePort


class FeatureEngine:
    def __init__(self, orange: OrangePort):
        self.orange = orange

    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        sim_swap_res: SimSwapResult = await self.orange.get_sim_swap(
            ctx.phone_number
        )
        return FeatureSet(sim_swap_res.last_swape_date)
