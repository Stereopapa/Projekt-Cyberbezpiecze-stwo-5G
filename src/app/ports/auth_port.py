from abc import ABC, abstractmethod
from typing import Optional


class APIKeyValidatorPort(ABC):
    @abstractmethod
    async def validate(self, api_key: str) -> Optional[int]:
        pass
