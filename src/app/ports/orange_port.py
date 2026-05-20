from abc import ABC, abstractmethod

from src.api.schemas.auth import KycData
from src.app.shared.contracts import (
    CamaraAdapterKycResponse,
    CamaraAdapterSimSwapResponse,
    CamaraAdapterLocationResponse,
    CamaraAdapterRoamingResponse,
    CamaraAdapterDeviceSwapResponse,
)


class OrangeCamaraPort(ABC):
    @abstractmethod
    async def check_phone_sim_swap(
        self, phone_number: str, max_age: int
    ) -> bool:
        pass

    @abstractmethod
    async def retrieve_sim_swap_date(
        self, phone_number: str
    ) -> CamaraAdapterSimSwapResponse:
        pass

    @abstractmethod
    async def retrieve_roaming_data(
        self, phone_number: str
    ) -> CamaraAdapterRoamingResponse:
        pass

    @abstractmethod
    async def retrieve_kyc_match(
        self, phone_number: str, kyc: KycData
    ) -> CamaraAdapterKycResponse:
        pass

    @abstractmethod
    async def retrieve_device_swap_data(
        self, phone_number: str
    ) -> CamaraAdapterDeviceSwapResponse:
        pass

    @abstractmethod
    async def retrieve_device_location(
        self, phone_number: str
    ) -> CamaraAdapterLocationResponse:
        pass
