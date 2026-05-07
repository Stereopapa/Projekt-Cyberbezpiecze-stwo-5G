from abc import ABC, abstractmethod

from src.app.shared.contracts import FeatureSet


class MLScorerPort(ABC):
    @abstractmethod
    async def score(self, features: FeatureSet) -> float:
        pass
