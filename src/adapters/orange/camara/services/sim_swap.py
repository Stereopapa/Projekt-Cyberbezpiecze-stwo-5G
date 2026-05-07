from typing import Final, Optional
from datetime import datetime

from src.adapters.networking.http_client import HttpClient, HttpRequest
from .orange_service_base import OrangeServiceBase
from ...schemas.camara import (
    CreateSimSwapDate,
    CreateCheckSimSwap,
    SimSwapInfo,
    CheckSimSwapInfo,
    PhoneNumber,
)


class OrangeSimSwapService(OrangeServiceBase):
    def __init__(
        self, base_url: str, http_client: HttpClient, access_token: str
    ) -> None:
        super().__init__(base_url, http_client, access_token)
        self._retrieve_date_url: Final[str] = f"{base_url}/retrieve-date"
        self._check_url: Final[str] = f"{base_url}/check"
        print("OrangeSimSwapService Created")

    async def retrieve_date(self, phone_number: str) -> Optional[datetime]:
        sim_swap_payload = CreateSimSwapDate(
            phoneNumber=PhoneNumber(phone_number)
        ).model_dump()
        request = HttpRequest(
            self._retrieve_date_url, "POST", [], sim_swap_payload
        )
        request = self._set_default_headers(request)
        response = await self._http_client.send_request(request)
        response.raise_for_status()
        sim_swap_response = SimSwapInfo.model_validate(response.body)
        sim_change: str | None = sim_swap_response.latestSimChange
        return datetime.fromisoformat(sim_change) if sim_change else None

    async def check(self, phone_number: str, max_age: int) -> bool:
        sim_swap_payload = CreateCheckSimSwap(
            phoneNumber=PhoneNumber(phone_number), maxAge=max_age
        ).model_dump()
        request = HttpRequest(self._check_url, "POST", [], sim_swap_payload)
        request = self._set_default_headers(request)
        response = await self._http_client.send_request(request)
        response.raise_for_status()
        sim_swap_response = CheckSimSwapInfo.model_validate(response.body)
        return sim_swap_response.swapped
