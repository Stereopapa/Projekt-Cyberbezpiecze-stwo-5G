from fastapi import Request
from app.app.auth_orchestrator import AuthOrchestrator


def get_orchestrator(request: Request) -> AuthOrchestrator:
    orchestrator: AuthOrchestrator = request.app.state.orchestrator
    return orchestrator
