from typing import Any

from sqlalchemy import delete, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import MultipleResultsFound

from src.adapters.company_info.db import CompanyInfoDB
from src.adapters.company_info.models import Company, User
from src.app.ports.company_info import (
    CompanyInfoDataIntegrityError,
    CompanyInfoDBPort,
    CompanyInfoNotFoundError,
    CompanyInfoRecord,
)


class CompanyInfoDBAdapter(CompanyInfoDBPort):
    def __init__(self, url: str):
        self._db = CompanyInfoDB(url)

    async def init_models(self) -> None:
        await self._db.init_models()

    async def get_company_user_info(
        self, company_id: int, phone_number: str
    ) -> CompanyInfoRecord:
        async with self._db.get_session() as session:
            query = (
                select(
                    User.user_id,
                    User.user_feature_baselines,
                    Company.geolocation_info,
                )
                .join(Company, Company.client_id == User.client_id)
                .where(
                    User.client_id == company_id,
                    User.phone_number == phone_number,
                )
            )
            try:
                res = await session.execute(query)
                row = res.one_or_none()
            except MultipleResultsFound as exc:
                raise CompanyInfoDataIntegrityError(
                    "Multiple users found for given company and phone number."
                ) from exc

            if row is None:
                raise CompanyInfoNotFoundError(
                    "Company or user data not found for provided context."
                )

            return CompanyInfoRecord(
                user_id=row.user_id,
                user_feature_baselines=row.user_feature_baselines,
                geolocation_info=row.geolocation_info,
            )

    async def upsert_company_user(
        self,
        *,
        client_id: int,
        api_key_hash: str,
        geolocation_info: dict[str, Any],
        user_id: int,
        phone_number: str,
        user_feature_baselines: dict[str, Any],
    ) -> None:
        async with self._db.get_session() as session:
            company_insert = insert(Company).values(
                client_id=client_id,
                api_key_hash=api_key_hash,
                geolocation_info=geolocation_info,
            )
            company_upsert = company_insert.on_conflict_do_update(
                index_elements=[Company.client_id],
                set_={
                    "api_key_hash": api_key_hash,
                    "geolocation_info": geolocation_info,
                },
            )
            await session.execute(company_upsert)

            user_insert = insert(User).values(
                user_id=user_id,
                client_id=client_id,
                phone_number=phone_number,
                user_feature_baselines=user_feature_baselines,
            )
            user_upsert = user_insert.on_conflict_do_update(
                index_elements=[User.user_id],
                set_={
                    "client_id": client_id,
                    "phone_number": phone_number,
                    "user_feature_baselines": user_feature_baselines,
                },
            )
            await session.execute(user_upsert)

    async def delete_company_user(self, *, client_id: int, user_id: int) -> None:
        async with self._db.get_session() as session:
            await session.execute(delete(User).where(User.user_id == user_id))
            await session.execute(
                delete(Company).where(Company.client_id == client_id)
            )
