import asyncio

from src.app.engines.decision.ml_model import MLModel
from src.app.ports.ml_scorer import MLScorerPort
from src.app.shared.contracts import FeatureSet


class MLOrchestrator(MLScorerPort):
    def __init__(self, models: list[MLModel]):
        self.models = models

    async def score(self, features: FeatureSet) -> float:
        if not self.models:
            return 1.0
        predictions = await asyncio.gather(
            *[m.predict(features) for m in self.models]
        )
        importances = [m.importance for m in self.models]
        total_importance = sum(importances)
        return sum(
            pred * (importance / total_importance)
            for pred, importance in zip(predictions, importances)
        )
