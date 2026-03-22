from app.app.ports.decision_port import DecisionPort
from app.app.models import FeatureSet, Decision, AuthContext
from app.app.ports.feature_port import FeaturePort
from app.api.schemas.auth import AuthRequest, AuthResponse


class AuthOrchestrator:
    def __init__(self, decision: DecisionPort, feature: FeaturePort):
        self.decision = decision
        self.feature = feature

    async def handle(self, req: AuthRequest) -> AuthResponse:
        ctx = AuthContext(req.phone_number)
        features_set: FeatureSet = await self.feature.get_features(ctx)

        decision = await self.decision.evaluate(features=features_set)

        return AuthResponse(
            decision=decision.res, trust_score=decision.trust_score
        )
