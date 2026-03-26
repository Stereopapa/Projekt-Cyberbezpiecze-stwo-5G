from src.adapters.orange.auth import orange_auth_adapter
from src.app.ports.orange_port import OrangeCamaraPort
from src.adapters.orange.schemas.camara import (
    CreateCheckSimSwap,
    CheckSimSwapInfo,
    PhoneNumber,
    CreateSimSwapDate,
    SimSwapInfo,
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

    async def retrieve_sim_swap_date(self, phone_number: str) -> str:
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
        return sim_swap_date if sim_swap_date is not None else "None"


orange_camara_adapter: OrangeCamaraAdapter = OrangeCamaraAdapter()
