from fastapi import APIRouter, Depends
from src.api.schemas.auth import (
    AuthRequest,
    AuthResponse,
    ValidateAPIKeyResponse,
)
from src.api.dependencies import get_orchestrator, get_requesting_company
from src.app.auth_orchestrator import AuthOrchestrator


router = APIRouter()


@router.post("/auth", response_model=AuthResponse)
async def auth(
    request: AuthRequest,
    orchestrator: AuthOrchestrator = Depends(get_orchestrator),
) -> AuthResponse:
    return await orchestrator.handle(request)


@router.get("/validate-api-key", response_model=ValidateAPIKeyResponse)
async def validate_api_key(
    company_id: int = Depends(get_requesting_company),
) -> ValidateAPIKeyResponse:
    return ValidateAPIKeyResponse(valid=True)
