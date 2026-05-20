from dataclasses import dataclass

from pydantic import BaseModel

from src.app.shared.contracts import KycData


class AuthRequest(BaseModel):
    phone_number: str
    company_id: int
    data: KycData | None = None


class AuthResponse(BaseModel):
    decision: str
    trust_score: float
