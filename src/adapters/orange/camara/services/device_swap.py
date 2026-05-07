from typing import Final

from src.adapters.networking.http_client import HttpClient, HttpRequest
from ...schemas.camara import (
    DeviceSwapInfo,
    CreateDeviceSwapDate,
    CreateCheckDeviceSwap,
    CheckDeviceSwapInfo,
    PhoneNumber,
)
from .orange_service_base import OrangeServiceBase


class OrangeDeviceSwapService(OrangeServiceBase):
    def __init__(
        self, base_url: str, http_client: HttpClient, access_token: str
    ) -> None:
        super().__init__(base_url, http_client, access_token)
        self._retrieve_date_url: Final[str] = f"{base_url}/retrieve-date"
        self._check_url: Final[str] = f"{base_url}/check"
        print("OrangeDeviceSwapService Created")

    async def retrieve_date(self, phone_number: str) -> DeviceSwapInfo:
        device_swap_payload = CreateDeviceSwapDate(
            phoneNumber=PhoneNumber(phone_number)
        ).model_dump()

        request = HttpRequest(
            self._retrieve_date_url, "POST", [], device_swap_payload
        )
        request = self._set_default_headers(request)
        response = await self._http_client.send_request(request)
        response.raise_for_status()
        device_swap_response = DeviceSwapInfo.model_validate(response.body)
        return device_swap_response

    async def check(self, phone_number: str, max_age: int) -> bool:
        device_swap_payload = CreateCheckDeviceSwap(
            phoneNumber=PhoneNumber(phone_number), maxAge=max_age
        ).model_dump()
        request = HttpRequest(self._check_url, "POST", [], device_swap_payload)
        request = self._set_default_headers(request)
        response = await self._http_client.send_request(request)
        response.raise_for_status()
        device_swap_response = CheckDeviceSwapInfo.model_validate(
            response.body
        )
        return device_swap_response.swapped
