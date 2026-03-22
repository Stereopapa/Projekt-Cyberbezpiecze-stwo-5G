import httpx

from typing import Any, Optional, Literal
from enum import Enum
from dataclasses import dataclass


HttpMethodType = Literal["GET", "POST", "PUT", "DELETE"]


class HttpClientException(Exception):
    def __init__(
        self,
        status_code: int,
        url: str,
        res_data: Optional[dict[str, Any]] = None,
    ):
        self.status_code = status_code
        self.url = url
        self.response_data = res_data

        message = f"Error from HTTP Client ({status_code} on url '{url}'. Details: {res_data})"
        super().__init__(message)


class HttpStatusCode(Enum):
    OK = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    NOT_FOUND = 404
    SERVER_ERROR = 500
    BAD_GATEWAY = 502
    UNDEFINED = 0


@dataclass
class HttpResponse:
    status_code: HttpStatusCode
    is_success: bool
    body: dict[str, Any] | None


def _to_status_code_enum(status_code: int) -> HttpStatusCode:
    for code in HttpStatusCode:
        if code.value == status_code:
            return HttpStatusCode(status_code)

    return HttpStatusCode.UNDEFINED


class HttpClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient()

    async def close(self) -> None:
        await self._client.aclose()

    async def send_http_request(
        self,
        url: str,
        method: HttpMethodType,
        headers: Optional[dict[str, str]] = None,
        payload: Optional[dict[str, Any]] = None,
    ) -> HttpResponse:

        is_form_data = (
            headers
            and headers.get("Content-Type")
            == "application/x-www-form-urlencoded"
        )

        if is_form_data:
            response = await self._client.request(
                method=method, url=url, headers=headers, data=payload
            )
        else:
            response = await self._client.request(
                method=method, url=url, headers=headers, json=payload
            )

        try:
            parsed_data = response.json()
        except ValueError:
            parsed_data = None

        if not response.is_success:
            raise HttpClientException(
                status_code=response.status_code, url=url, res_data=parsed_data
            )

        return HttpResponse(
            status_code=_to_status_code_enum(response.status_code),
            is_success=response.is_success,
            body=parsed_data,
        )


http_client: HttpClient = HttpClient()
