from src.adapters.networking.http_client import HttpClient, HttpRequest


class OrangeServiceBase:
    def __init__(
        self, base_url: str, http_client: HttpClient, access_token: str
    ) -> None:
        self._base_url = base_url
        self._http_client = http_client
        self._access_token = access_token

    def _set_default_headers(self, request: HttpRequest) -> HttpRequest:
        request.add_header("Content-Type", "application/json")
        request.add_header("Authorization", self._access_token)
        return request
