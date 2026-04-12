from fastapi import Request
from src.app.auth_orchestrator import AuthOrchestrator
from fastapi import Header, HTTPException
from src.bootstrap.factories import get_api_key_validator_service


def get_orchestrator(request: Request) -> AuthOrchestrator:
    orchestrator: AuthOrchestrator = request.app.state.orchestrator
    return orchestrator

def get_api_key_validator(x_api_key: str = Header(None)):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="Missing API key")
    validator = get_api_key_validator_service()

    def validate():
        company = validator.validate(x_api_key)
        if not company:
            raise HTTPException(status_code=403, detail="Invalid API key")
        return company
    return validate
