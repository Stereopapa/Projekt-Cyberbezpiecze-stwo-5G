from fastapi import APIRouter, Depends
from src.api.schemas.auth import AuthRequest, AuthResponse
from src.api.dependencies import get_orchestrator
from src.app.auth_orchestrator import AuthOrchestrator
from src.api.dependencies import get_api_key_validator
from src.api.schemas.auth import ValidateAPIKeyResponse

router = APIRouter()


@router.post("/auth", response_model=AuthResponse)
async def auth(
    request: AuthRequest,
    orchestrator: AuthOrchestrator = Depends(get_orchestrator),
) -> AuthResponse:
    return await orchestrator.handle(request)

@router.get("/validate-api-key", response_model=ValidateAPIKeyResponse)
def validate_api_key(validator = Depends(get_api_key_validator)):
    company = validator()

    return {
        "company_id": company["id"],
        "company_name": company["name"]
    }
