from abc import ABC, abstractmethod
from app.app.models import SimSwapResult


class OrangePort(ABC):
    @abstractmethod
    async def get_sim_swap(self, phone_number: str) -> SimSwapResult:
        pass
