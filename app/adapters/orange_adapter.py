import requests

from app.app.models import SimSwapResult
from app.app.ports.orange_port import OrangePort
from app.adapters.camara_auth import orange_oauth_client
from app.config import ORANGE_BASE_URL
from typing import Any


class OrangeAdapter(OrangePort):
    def __init__(self) -> None:
        self.url = ORANGE_BASE_URL

    async def get_sim_swap(self, phone_number: str) -> Any:
        token = orange_oauth_client.get_token()

        headers = {"Authorization": f"Bearer {token}"}

        response = requests.post(
            f"{self.url}/sim-swap/v1/retrieve-date",
            headers=headers,
            json={"phoneNumber": phone_number},
            timeout=5,
        )

        data = response.json()
        return SimSwapResult(last_swape_date=data.get("latestSimChange"))
