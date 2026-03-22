from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.bootstrap.factories import make_orchestrator


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.orchestrator = await make_orchestrator()
    yield
