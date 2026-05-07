from abc import ABC, abstractmethod

from src.app.shared.contracts import FeatureSet


class MLModel(ABC):
    def __init__(self, importance: int):
        self.importance = importance

    @abstractmethod
    async def predict(self, features: FeatureSet) -> float:
        pass
