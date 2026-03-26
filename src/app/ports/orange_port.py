from abc import ABC, abstractmethod


class OrangeCamaraPort(ABC):
    @abstractmethod
    async def check_phone_sim_swap(
        self, phone_number: str, max_age: int
    ) -> bool:
        pass

    @abstractmethod
    async def retrieve_sim_swap_date(self, phone_number: str) -> str:
        pass
