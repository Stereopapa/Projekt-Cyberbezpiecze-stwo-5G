from enum import Enum
from typing import Self


class HttpStatusCode(int, Enum):
    OK = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    NOT_FOUND = 404
    UNPROCESSABLE_ENTITY = 422
    SERVER_ERROR = 500
    BAD_GATEWAY = 502
    UNDEFINED = 0

    @classmethod
    def from_integer(cls, value: int) -> Self:
        try:
            return cls(value)
        except ValueError:
            return cls(HttpStatusCode.UNDEFINED)
