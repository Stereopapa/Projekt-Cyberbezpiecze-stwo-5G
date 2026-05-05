from dataclasses import dataclass, field
from typing import Optional, Any, Self, Literal


HttpMethodType = Literal["GET", "POST", "PUT", "DELETE"]


@dataclass(frozen=True)
class HttpHeader:
    name: str
    value: str


@dataclass
class HttpRequest:
    uri: str = field(default="")
    method: HttpMethodType = field(default="GET")
    headers: list[HttpHeader] = field(default_factory=list)
    payload: Optional[dict[str, Any]] = None

    _header_index: dict[str, list[str]] = field(
        default_factory=dict, init=False, repr=False)

    def __post_init__(self) -> None:
        for header in self.headers:
            self._add_to_index(header.name, header.value)

    def add_header(self, name: str, value: str) -> Self:
        self.headers.append(HttpHeader(name, value))
        self._add_to_index(name, value)
        return self

    def get_header(self, name: str, default: Any = None) -> str | None:
        values = self._header_index.get(name.lower())
        return values[0] if values else default

    def get_header_all(self, name: str) -> list[str]:
        return self._header_index.get(name.lower(), [])

    def _add_to_index(self, name: str, value: str) -> None:
        key = name.lower()
        if key not in self._header_index:
            self._header_index[key] = []
        self._header_index[key].append(value)
