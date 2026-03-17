from pydantic import BaseModel, Field


class SimSwapCheckRequest(BaseModel):
    phoneNumber: str = Field(pattern=r"^\+[1-9][0-9]{4,14}$")
    maxAge: int


class SimSwapCheckResponse(BaseModel):
    swapped: bool
