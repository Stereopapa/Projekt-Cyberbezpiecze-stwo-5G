from pydantic import BaseModel


class OrangeAuthUserRequest(BaseModel):
    grant_type: str = "client_credentials"


class OrangeAuthUserResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
