import time

from app.models.auth_models import (
    OrangeAuthUserRequest,
    OrangeAuthUserResponse,
)
from app.models.secrets import settings
from app.networking.http_client import http_client, HttpMethod
from typing import Final, Optional
from dataclasses import dataclass


@dataclass
class OrangeToken:
    access_token: str
    token_type: str
    expires_at: float


def _token_from_response(response: OrangeAuthUserResponse) -> OrangeToken:
    token_type = response.token_type
    access_token = response.access_token
    expiration_ts = time.time() + response.expires_in
    return OrangeToken(access_token, token_type, expiration_ts)


class OrangeAuthAdapter:
    def __init__(self) -> None:
        # This is temporary implementation just for test use
        # Ultimately tokens will be store in database
        self.temp_user_access_token: Optional[OrangeToken] = None
        self.temp_admin_access_token: Optional[OrangeToken] = None

    async def get_user_token(self) -> str:
        if self.temp_user_access_token:
            token_type = self.temp_user_access_token.token_type
            access_token = self.temp_user_access_token.access_token
            return f"{token_type} {access_token}"

        orange_response = await self._request_orange_user_token()
        token = _token_from_response(orange_response)
        self.temp_user_access_token = token

        return f"{token.token_type} {token.access_token}"

    async def get_admin_token(self) -> str:
        if self.temp_admin_access_token:
            token_type = self.temp_admin_access_token.token_type
            access_token = self.temp_admin_access_token.access_token
            return f"{token_type} {access_token}"

        orange_response = await self._request_orange_user_token()
        token = _token_from_response(orange_response)
        self.temp_admin_access_token = token

        return f"{token.token_type} {token.access_token}"

    async def _request_orange_user_token(self) -> OrangeAuthUserResponse:
        url: Final = (
            "https://api.orange.com/openidconnect/playground/v1.0/token"
        )

        headers: dict[str, str] = {
            "Authorization": settings.authorization_header,
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
        }

        request_payload = OrangeAuthUserRequest().model_dump()
        response = await http_client.send_http_request(
            url,
            method=HttpMethod.POST,
            headers=headers,
            payload=request_payload,
        )
        return OrangeAuthUserResponse.model_validate(response.data)

    async def _request_orange_admin_token(self) -> OrangeAuthUserResponse:
        url: Final = "https://api.orange.com/oauth/v3/token"
        headers: dict[str, str] = {
            "Authorization": settings.authorization_header,
            "Content-Type": "application/x-www-form-urlencoded",
        }

        request_payload = OrangeAuthUserRequest().model_dump()
        response = await http_client.send_http_request(
            url,
            method=HttpMethod.POST,
            headers=headers,
            payload=request_payload,
        )

        if not response.is_success:
            print(
                f"HTTP ERROR: {response.status_code.name}, data: {response.data}"
            )

        return OrangeAuthUserResponse.model_validate(response.data)


orange_auth_adapter = OrangeAuthAdapter()
