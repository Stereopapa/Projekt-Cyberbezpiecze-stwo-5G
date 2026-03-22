from abc import ABC, abstractmethod
from app.app.models import FeatureSet, AuthContext


class FeaturePort(ABC):
    @abstractmethod
    async def get_features(self, ctx: AuthContext) -> FeatureSet:
        pass
