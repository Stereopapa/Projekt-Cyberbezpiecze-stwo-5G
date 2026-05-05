from enum import Enum


class HttpStatusCode(int, Enum):
    OK = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    NOT_FOUND = 404
    SERVER_ERROR = 500
    BAD_GATEWAY = 502
    UNDEFINED = 0


def to_status_code_enum(status_code: int) -> HttpStatusCode:
    try:
        return HttpStatusCode(status_code)
    except ValueError:
        return HttpStatusCode.UNDEFINED
