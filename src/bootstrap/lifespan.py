from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from src.bootstrap.factories import make_orchestrator


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    app.state.orchestrator = await make_orchestrator()
    yield
