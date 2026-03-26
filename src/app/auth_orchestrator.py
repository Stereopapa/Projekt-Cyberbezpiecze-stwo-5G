from src.app.ports.decision_port import DecisionPort
from src.app.shared.contracts import FeatureSet, AuthContext
from src.app.ports.feature_port import FeaturePort
from src.api.schemas.auth import AuthRequest, AuthResponse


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
