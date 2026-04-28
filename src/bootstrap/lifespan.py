import asyncio
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from src.bootstrap.factories import (
    make_company_info_local,
    make_orchestrator,
    make_event_store_local,
    make_queue,
)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    event_store = make_event_store_local()
    company_info = make_company_info_local()
    await event_store.init_models()
    await company_info.init_models()
    queue = make_queue(event_store)
    app.state.orchestrator = make_orchestrator(queue, company_info)

    task = asyncio.create_task(queue.consume())
    yield
    task.cancel()
