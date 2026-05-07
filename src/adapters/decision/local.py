from src.app.ports.decision_port import DecisionPort
from src.app.shared.contracts import FeatureSet, Decision
from src.app.engines.decision.engine import DecisionEngine


class LocalDecisionAdapter(DecisionPort):
    def __init__(self, engine: DecisionEngine):
        self.engine = engine

    async def evaluate(self, features: FeatureSet) -> Decision:
        return await self.engine.evaluate(features)
