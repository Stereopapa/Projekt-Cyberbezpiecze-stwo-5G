from fastapi import APIRouter, Depends
from src.api.schemas.auth import AuthRequest, AuthResponse
from src.api.dependencies import get_orchestrator
from src.app.auth_orchestrator import AuthOrchestrator

router = APIRouter()


@router.post("/auth", response_model=AuthResponse)
async def auth(
    request: AuthRequest,
    orchestrator: AuthOrchestrator = Depends(get_orchestrator),
) -> AuthResponse:
    return await orchestrator.handle(request)
