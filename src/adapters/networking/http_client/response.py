from dataclasses import dataclass
from typing import Any

from .status import HttpStatusCode


@dataclass
class HttpResponse:
    status_code: HttpStatusCode
    is_success: bool
    body: dict[str, Any] | None
