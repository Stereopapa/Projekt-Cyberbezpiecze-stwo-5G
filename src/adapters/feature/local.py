from src.app.ports.feature_port import FeaturePort
from src.app.shared.contracts import FeatureSet, AuthContext
from src.app.engines.feature_engine import FeatureEngine


class LocalFeatureAdapter(FeaturePort):
    def __init__(self, engine: FeatureEngine):
        self.engine = engine

    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        return await self.engine.get_features(ctx)
