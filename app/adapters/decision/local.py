from app.app.ports.decision_port import DecisionPort
from app.app.models import FeatureSet, Decision
from app.app.engines.decision_engine import DecisionEngine


class LocalDecisionAdapter(DecisionPort):
    def __init__(self, engine: DecisionEngine):
        self.engine = engine

    async def evaluate(self, features: FeatureSet) -> Decision:
        return await self.engine.evaluate(features)
