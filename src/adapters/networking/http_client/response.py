from dataclasses import dataclass
from typing import Any

from .status import HttpStatusCode
from .exceptions import HttpClientException, HttpServerException


@dataclass
class HttpResponse:
    status_code: HttpStatusCode
    is_success: bool
    body: dict[str, Any] | None

    def raise_for_status(self) -> None:
        if 400 <= self.status_code < 500:
            raise HttpClientException(self.status_code, self.body)
        elif 500 <= self.status_code < 600:
            raise HttpServerException(self.status_code, self.body)
        else:
            return None
