import asyncio

from src.app.ports.decision_port import DecisionPort
from src.app.ports.message_queue import MessageQueuePort
from src.app.shared.contracts import AuthContext, AuthEvent
from src.app.ports.feature_port import FeaturePort
from src.api.schemas.auth import AuthRequest, AuthResponse


class AuthOrchestrator:
    def __init__(
        self,
        decision: DecisionPort,
        feature: FeaturePort,
        queue: MessageQueuePort,
    ):
        self.decision = decision
        self.feature = feature
        self.queue = queue

    async def handle(self, req: AuthRequest) -> AuthResponse:
        ctx = AuthContext(req.phone_number, req.company_id)
        user_id = 0  # TODO await company_info.get_user_id(ctx.phone_number, ctx.company_id)
        features_set = await self.feature.get_features(ctx)

        decision = await self.decision.evaluate(features=features_set)

        asyncio.create_task(
            self.queue.publish(
                AuthEvent(
                    user_id=user_id,
                    company_id=ctx.company_id,
                    decision=decision,
                    feature_set=features_set,
                )
            )
        )
        return AuthResponse(
            decision=decision.verdict.value, trust_score=decision.trust_score
        )
