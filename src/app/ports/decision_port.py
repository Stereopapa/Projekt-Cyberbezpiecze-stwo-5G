from abc import ABC, abstractmethod
from dataclasses import dataclass
from src.app.shared.contracts import FeatureSet, Decision


@dataclass
class DecisionPort(ABC):
    @abstractmethod
    async def evaluate(self, features: FeatureSet) -> Decision:
        pass
