from app.adapters.orange_auth_adapter import orange_auth_adapter
from app.models.camara_models import SimSwapCheckRequest, SimSwapCheckResponse
from app.networking.http_client import http_client, HttpMethod
from typing import Final


class OrangeCamaraAdapter:
    def __init__(self) -> None:
        pass

    async def check_phone_sim_swap(
        self, phone_number: str, max_age: int
    ) -> bool:
        url: Final = (
            "https://api.orange.com/camara/playground/api/sim-swap/v1/check"
        )
        sim_swap_req = SimSwapCheckRequest(
            phoneNumber=phone_number, maxAge=max_age
        )

        headers: dict[str, str] = {
            "Authorization": await orange_auth_adapter.get_admin_token(),
            "Content-Type": "application/json",
        }

        payload = sim_swap_req.model_dump()
        response = await http_client.send_http_request(
            url, method=HttpMethod.POST, headers=headers, payload=payload
        )

        check_response = SimSwapCheckResponse.model_validate(response.data)
        return check_response.swapped


orange_camara_adapter: OrangeCamaraAdapter = OrangeCamaraAdapter()
