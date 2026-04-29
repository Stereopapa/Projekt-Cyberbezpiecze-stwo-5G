from abc import ABC, abstractmethod

from src.app.shared.contracts import AuthEvent


class EventStorePort(ABC):
    @abstractmethod
    async def save_event(self, event: AuthEvent) -> None:
        pass
