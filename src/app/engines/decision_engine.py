from src.app.shared.contracts import FeatureSet, Decision


class DecisionEngine:
    async def evaluate(self, features: FeatureSet) -> Decision:
        return Decision(res="Allow", trust_score=0.0)
