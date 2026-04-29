import asyncio

from src.app.ports.event_store import EventStorePort
from src.app.ports.message_queue import MessageQueuePort
from src.app.shared.contracts import AuthEvent


class LocalMessageQueueAdapter(MessageQueuePort):
    def __init__(self, event_store: EventStorePort):
        self._queue: asyncio.Queue[AuthEvent] = asyncio.Queue()
        self._event_store = event_store

    async def publish(self, event: AuthEvent) -> None:
        await self._queue.put(event)

    async def consume(self) -> None:
        while True:
            event = await self._queue.get()
            try:
                await self._event_store.save_event(event)
            finally:
                self._queue.task_done()
