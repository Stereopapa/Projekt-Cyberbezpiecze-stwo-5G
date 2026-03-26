from abc import ABC, abstractmethod
from src.app.shared.contracts import FeatureSet, AuthContext


class FeaturePort(ABC):
    @abstractmethod
    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        pass
