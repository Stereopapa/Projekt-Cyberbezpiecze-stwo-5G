from src.adapters.orange.auth import orange_auth_adapter
from src.app.ports.orange_port import OrangeCamaraPort
from src.adapters.orange.schemas.camara import (
    CreateCheckSimSwap,
    CheckSimSwapInfo,
    PhoneNumber,
    CreateSimSwapDate,
    SimSwapInfo,
)

from src.app.shared.contracts import (
    CamaraAdapterSimSwapResponse,
    CamaraAdapterRoamingResponse,
    CamaraAdapterDeviceSwapResponse,
    CamaraAdapterLocationResponse,
    CamaraAdapterKycResponse,
    KycData,
)

from src.adapters.networking.http_client import http_client
from typing import Final

# For now this camara adapter serves as a single class
# but perhaps we want to split it into sub modules for each
# individual api? e.g. separate class for Sim Swap, KYC Match etc.


async def _create_auth_json_header() -> dict[str, str]:
    return {
        "Authorization": await orange_auth_adapter.get_user_token(),
        "Content-Type": "application/json",
    }


class OrangeCamaraAdapter(OrangeCamaraPort):
    def __init__(self) -> None:
        pass

    async def check_phone_sim_swap(
        self, phone_number: str, max_age: int
    ) -> bool:
        url: Final = (
            "https://api.orange.com/camara/playground/api/sim-swap/v1/check"
        )
        sim_swap_req = CreateCheckSimSwap(
            phoneNumber=PhoneNumber(phone_number), maxAge=max_age
        )

        headers = await _create_auth_json_header()

        payload = sim_swap_req.model_dump()
        response = await http_client.send_http_request(
            url, method="POST", headers=headers, payload=payload
        )

        check_response = CheckSimSwapInfo.model_validate(response.body)
        return check_response.swapped

    async def retrieve_sim_swap_date(
        self, phone_number: str
    ) -> CamaraAdapterSimSwapResponse:
        url: Final = "https://api.orange.com/camara/playground/api/sim-swap/v1/retrieve-date"
        sim_swap_date_req = CreateSimSwapDate(
            phoneNumber=PhoneNumber(phone_number)
        )

        headers = await _create_auth_json_header()
        payload = sim_swap_date_req.model_dump()
        response = await http_client.send_http_request(
            url, method="POST", headers=headers, payload=payload
        )

        response_info = SimSwapInfo.model_validate(response.body)
        sim_swap_date = response_info.latestSimChange
        return CamaraAdapterSimSwapResponse(
            latest_sim_change=sim_swap_date, supported=True
        )

    async def retrieve_roaming_data(
        self, phone_number: str
    ) -> CamaraAdapterRoamingResponse:
        return CamaraAdapterRoamingResponse(
            is_roaming=False,
            country_name=None,
            last_status_time="2025-01-10T08:30:00.000Z",
            supported=True,
        )

    async def retrieve_kyc_match(
        self, phone_number: str, kyc: KycData
    ) -> CamaraAdapterKycResponse:
        return CamaraAdapterKycResponse(
            name_match=True,
            name_score=None,
            email_match=True,
            postal_code_match=True,
            supported=True,
        )

    async def retrieve_device_swap_data(
        self, phone_number: str
    ) -> CamaraAdapterDeviceSwapResponse:
        return CamaraAdapterDeviceSwapResponse(
            latest_device_change="2025-01-10T08:30:00.000Z",
            supported=True,
        )

    async def retrieve_device_location(
        self, phone_number: str
    ) -> CamaraAdapterLocationResponse:
        return CamaraAdapterLocationResponse(
            latitude=52.2297,
            longitude=21.0122,
            radius_m=500.0,
            last_location_time="2025-01-10T08:30:00.000Z",
            supported=True,
        )
