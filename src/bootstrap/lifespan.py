import asyncio
from contextlib import asynccontextmanager
from typing import AsyncGenerator
from src.bootstrap.factories import make_api_key_validator

from fastapi import FastAPI
from src.bootstrap.factories import (
    make_orchestrator,
    make_event_store_local,
    make_queue,
)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    event_store = make_event_store_local()
    await event_store.init_models()
    queue = make_queue(event_store)
    app.state.orchestrator = make_orchestrator(queue)
    app.state.api_key_validator = make_api_key_validator()

    task = asyncio.create_task(queue.consume())
    yield
    task.cancel()
