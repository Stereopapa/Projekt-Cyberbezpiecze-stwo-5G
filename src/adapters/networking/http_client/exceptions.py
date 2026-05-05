from typing import Optional, Any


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
