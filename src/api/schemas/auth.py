from pydantic import BaseModel


class AuthRequest(BaseModel):
    phone_number: str


class AuthResponse(BaseModel):
    decision: str
    trust_score: float

class ValidateAPIKeyResponse(BaseModel):
    company_id: int
    company_name: str
