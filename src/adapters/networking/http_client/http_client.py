from typing import Any, Optional

import httpx


from .request import HttpRequest, HttpMethodType
from .status import to_status_code_enum
from .response import HttpResponse
from .exceptions import HttpClientException


class HttpClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient()

    async def close(self) -> None:
        await self._client.aclose()

    async def send_request(self, req: HttpRequest) -> HttpResponse:
        httpx_headers = [(h.name, h.value) for h in req.headers]
        is_form_data = req.get_header(
            "Content-Type") == "application/x-www-form-urlencoded"

        return await self._send_httpx_request(
            url=req.uri,
            method=req.method,
            is_form_data=is_form_data,
            headers=httpx_headers,
            payload=req.payload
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

        if not response.is_success:
            raise HttpClientException(
                status_code=response.status_code, url=url, res_data=parsed_data
            )

        return HttpResponse(
            status_code=to_status_code_enum(response.status_code),
            is_success=response.is_success,
            body=parsed_data,
        )


http_client: HttpClient = HttpClient()
