from abc import ABC, abstractmethod
from dataclasses import dataclass
from app.app.models import FeatureSet, Decision


@dataclass
class DecisionPort(ABC):
    @abstractmethod
    async def evaluate(self, features: FeatureSet) -> Decision:
        pass
