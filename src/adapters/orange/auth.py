import time

from src.adapters.orange.schemas.auth import (
    OrangeAuthUserRequest,
    OrangeTokenResponse,
)
from src.bootstrap.secrets import get_settings
from src.adapters.networking.http_client import http_client
from typing import Final, Optional
from dataclasses import dataclass


@dataclass
class OrangeToken:
    access_token: str
    token_type: str
    expires_at: float

    @property
    def auth_header_form(self) -> str:
        return f"{self.token_type} {self.access_token}"

    def __str__(self) -> str:
        return self.auth_header_form


def _token_from_response(response: OrangeTokenResponse) -> OrangeToken:
    token_type = response.token_type
    access_token = response.access_token
    expiration_ts = time.time() + response.expires_in
    return OrangeToken(access_token, token_type, expiration_ts)


class OrangeAuthAdapter:
    def __init__(self) -> None:
        # This is temporary implementation just for test use
        # Ultimately tokens will be store in database
        self._temp_user_access_token: Optional[OrangeToken] = None
        self._temp_admin_access_token: Optional[OrangeToken] = None

    async def get_user_token(self) -> str:
        if self._temp_user_access_token:
            return self._temp_user_access_token.auth_header_form

        orange_response = await self._request_orange_user_token()
        token = _token_from_response(orange_response)
        self._temp_user_access_token = token

        return token.auth_header_form

    async def get_admin_token(self) -> str:
        if self._temp_admin_access_token:
            return self._temp_admin_access_token.auth_header_form

        orange_response = await self._request_orange_admin_token()
        token = _token_from_response(orange_response)
        self._temp_admin_access_token = token

        return token.auth_header_form

    async def _request_orange_user_token(self) -> OrangeTokenResponse:
        settings = get_settings()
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
            method="POST",
            headers=headers,
            payload=request_payload,
        )
        return OrangeTokenResponse.model_validate(response.body)

    async def _request_orange_admin_token(self) -> OrangeTokenResponse:
        settings = get_settings()
        url: Final = "https://api.orange.com/oauth/v3/token"
        headers: dict[str, str] = {
            "Authorization": settings.authorization_header,
            "Content-Type": "application/x-www-form-urlencoded",
        }

        request_payload = OrangeAuthUserRequest().model_dump()
        response = await http_client.send_http_request(
            url,
            method="POST",
            headers=headers,
            payload=request_payload,
        )

        return OrangeTokenResponse.model_validate(response.body)


orange_auth_adapter = OrangeAuthAdapter()
