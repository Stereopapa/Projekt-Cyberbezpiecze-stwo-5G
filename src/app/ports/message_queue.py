from abc import ABC, abstractmethod

from src.app.shared.contracts import AuthEvent


class MessageQueuePort(ABC):
    @abstractmethod
    async def publish(self, event: AuthEvent) -> None:
        pass

    @abstractmethod
    async def consume(self) -> None:
        pass
