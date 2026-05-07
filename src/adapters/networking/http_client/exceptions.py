from typing import Optional, Any


class HttpExceptionBase(Exception):
    def __init__(
        self,
        status_code: int,
        res_data: Optional[dict[str, Any]] = None,
        message: Optional[str] = None,
    ):
        self.status_code = status_code
        self.response_data = res_data
        super().__init__(message)


class HttpClientException(HttpExceptionBase):
    def __init__(
        self,
        status_code: int,
        res_data: Optional[dict[str, Any]] = None,
    ):
        message = (
            f"HTTP Client Error ({int(status_code)}). Details: {res_data}"
        )
        super().__init__(status_code, res_data, message)


class HttpServerException(HttpExceptionBase):
    def __init__(
        self, status_code: int, res_data: Optional[dict[str, Any]] = None
    ):
        message = (
            f"HTTP Server Error ({int(status_code)}). Details: {res_data})"
        )
        super().__init__(status_code, res_data, message)
