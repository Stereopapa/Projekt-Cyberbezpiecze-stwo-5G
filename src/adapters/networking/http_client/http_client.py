from typing import Any, Optional

import httpx


from .request import HttpRequest, HttpMethodType
from .status import HttpStatusCode
from .response import HttpResponse


class HttpClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient()

    async def close(self) -> None:
        await self._client.aclose()

    async def send_request(self, req: HttpRequest) -> HttpResponse:
        httpx_headers = [(h.name, h.value) for h in req.headers]
        is_form_data = (
            req.get_header("Content-Type")
            == "application/x-www-form-urlencoded"
        )

        return await self._send_httpx_request(
            url=req.uri_parsed,
            method=req.method,
            is_form_data=is_form_data,
            headers=httpx_headers,
            payload=req.payload,
        )

    async def _send_httpx_request(
        self,
        url: str,
        method: HttpMethodType,
        is_form_data: bool,
        headers: list[tuple[str, str]],
        payload: Optional[dict[str, Any]] = None,
    ) -> HttpResponse:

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

        return HttpResponse(
            status_code=HttpStatusCode.from_integer(response.status_code),
            is_success=response.is_success,
            body=parsed_data,
        )
