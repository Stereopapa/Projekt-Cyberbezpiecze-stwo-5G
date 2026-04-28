from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


class CompanyInfoError(Exception):
    pass


class CompanyInfoNotFoundError(CompanyInfoError):
    pass


class CompanyInfoDataIntegrityError(CompanyInfoError):
    pass


@dataclass
class CompanyInfoRecord:
    user_id: int
    user_feature_baselines: dict[str, Any]
    geolocation_info: dict[str, Any]


class CompanyInfoDBPort(ABC):
    @abstractmethod
    async def get_company_user_info(
        self, company_id: int, phone_number: str
    ) -> CompanyInfoRecord:
        pass
