from pydantic import BaseModel


class AuthRequest(BaseModel):
    phone_number: str
    company_id: int


class AuthResponse(BaseModel):
    decision: str
    trust_score: float


class ValidateAPIKeyResponse(BaseModel):
    company_id: int
