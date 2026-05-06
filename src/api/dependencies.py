from fastapi import Request, Header, HTTPException
from src.app.auth_orchestrator import AuthOrchestrator
from src.adapters.auth.in_memory import InMemoryAPIKeyValidator


def get_orchestrator(request: Request) -> AuthOrchestrator:
    orchestrator: AuthOrchestrator = request.app.state.orchestrator
    return orchestrator


async def get_requesting_company(
    request: Request,
    x_api_key: str = Header(...),
) -> int:
    validator: InMemoryAPIKeyValidator = request.app.state.api_key_validator
    company_id = await validator.validate(x_api_key)
    if not company_id:
        raise HTTPException(status_code=403, detail="Invalid API key")
    return company_id
