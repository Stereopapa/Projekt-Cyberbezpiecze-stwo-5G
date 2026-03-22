from fastapi import Request
from app.app.auth_orchestrator import AuthOrchestrator


def get_orchestrator(request: Request) -> AuthOrchestrator:
    return request.app.state.orchestrator
