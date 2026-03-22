from fastapi import APIRouter, Depends
from app.api.schemas.auth import AuthRequest, AuthResponse
from app.api.dependencies import get_orchestrator
from app.app.auth_orchestrator import AuthOrchestrator

router = APIRouter()


@router.post("/auth", response_model=AuthResponse)
async def auth(
    request: AuthRequest,
    orchestrator: AuthOrchestrator = Depends(get_orchestrator),
) -> AuthResponse:
    return await orchestrator.handle(request)
