from typing import Self

from src.app.ports.orange_port import OrangeCamaraPort
from src.adapters.networking.http_client import HttpClient
from .services import OrangeSimSwapService, OrangeDeviceSwapService, OrangeDeviceLocationRetrievalService
from ..auth_adapter import OrangeAuthAdapter


class OrangeCamaraAdapter(OrangeCamaraPort):
    def __init__(
        self,
        http_client: HttpClient,
        auth_adapter: OrangeAuthAdapter,
        user_token: str,
        admin_token: str,
    ) -> None:
        self._http_client: HttpClient = http_client
        self._auth_adapter: OrangeAuthAdapter = auth_adapter
        self._temp_user_access_token: str = user_token
        self._temp_admin_access_token: str = admin_token
        self._device_swap_service: OrangeDeviceSwapService = OrangeDeviceSwapService(
            "https://api.orange.com/camara/playground/api/device-swap/v0.2",
            http_client,
            user_token,
        )
        self._sim_swap_service: OrangeSimSwapService = OrangeSimSwapService(
            "https://api.orange.com/camara/playground/api/sim-swap/v1",
            http_client,
            user_token,
        )
        self._location_retrieval_service: OrangeDeviceLocationRetrievalService = OrangeDeviceLocationRetrievalService(
            "https://api.orange.com/camara/playground/api/location-retrieval/v0.3",
            http_client,
            user_token
        )

    @classmethod
    async def create(cls) -> Self:
        http_client = HttpClient()
        auth_adapter = OrangeAuthAdapter(http_client)
        user_token = await auth_adapter.get_user_token()
        admin_token = await auth_adapter.get_admin_token()
        return cls(http_client, auth_adapter, user_token, admin_token)

    @property
    def device_swap(self) -> OrangeDeviceSwapService:
        return self._device_swap_service

    @property
    def sim_swap(self) -> OrangeSimSwapService:
        return self._sim_swap_service

    @property
    def location_retrieval(self) -> OrangeDeviceLocationRetrievalService:
        return self._location_retrieval_service

    async def check_phone_sim_swap(
        self, phone_number: str, max_age: int
    ) -> bool:
        return False

    async def retrieve_sim_swap_date(self, phone_number: str) -> str:
        return ""
