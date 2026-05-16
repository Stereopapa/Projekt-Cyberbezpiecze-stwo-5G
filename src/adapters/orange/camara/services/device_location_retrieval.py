from typing import Final, Optional

from src.adapters.networking.http_client import HttpClient, HttpRequest, HttpStatusCode
from .orange_service_base import OrangeServiceBase
from .common import IPLike, validate_ip_addr
from ...schemas.camara import (
    Device, RetrievalLocationRequest, Location, Area, PhoneNumber)


class OrangeDeviceLocationRetrievalService(OrangeServiceBase):
    def __init__(self, base_url: str, http_client: HttpClient, access_token: str) -> None:
        super().__init__(base_url, http_client, access_token)
        self._retrieve_url: Final[str] = f"{base_url}/retrieve"
        print("OrangeDeviceLocationRetrievalService created")

    async def retrieve_location_by_number(self, phone_number: str, max_age: Optional[int] = None) -> Optional[Location]:
        device = Device(phoneNumber=PhoneNumber(phone_number))
        payload = RetrievalLocationRequest(
            device=device, maxAge=max_age).model_dump(exclude_none=True)
        print(payload)
        request = HttpRequest(self._retrieve_url, "POST", [], payload)
        request = self._set_default_headers(request)
        response = await self._http_client.send_request(request)
        print(f"Resposnse: {response.body}")
        if response.status_code == HttpStatusCode.NOT_FOUND or response.status_code == HttpStatusCode.UNPROCESSABLE_ENTITY:
            return None

        response.raise_for_status()
        location_response = Location.model_validate(response.body)
        return location_response

    async def retrieve_location_by_ipv4(self, ipv4_addr: IPLike, max_age: Optional[int] = None) -> Location:
        pass

    async def retrieve_location_by_ipv6(self, ipv6_addr: IPLike, max_age: Optional[int] = None) -> Location:
        pass
