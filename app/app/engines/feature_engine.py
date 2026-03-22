from app.app.models import AuthContext, FeatureSet


class FeatureEngine:
    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        return FeatureSet()
