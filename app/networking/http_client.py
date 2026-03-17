import httpx

from typing import Any, Optional
from enum import Enum
from dataclasses import dataclass


class HttpMethod(Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"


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
    data: dict[str, Any] | None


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
        method: HttpMethod,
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
                method=method.value, url=url, headers=headers, data=payload
            )
        else:
            response = await self._client.request(
                method=method.value, url=url, headers=headers, json=payload
            )

        try:
            parsed_data = response.json()
        except ValueError:
            parsed_data = None

        return HttpResponse(
            status_code=_to_status_code_enum(response.status_code),
            is_success=response.is_success,
            data=parsed_data,
        )


http_client: HttpClient = HttpClient()
