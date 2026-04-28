from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from src.adapters.company_info.base import Base


class Company(Base):
    __tablename__ = "companies"

    client_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, nullable=False
    )
    api_key_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    geolocation_info: Mapped[dict[str, Any]] = mapped_column(
        JSONB, nullable=False
    )


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint("client_id", "phone_number", name="uq_user_client_phone"),
    )

    user_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, nullable=False
    )
    client_id: Mapped[int] = mapped_column(
        ForeignKey("companies.client_id"), nullable=False
    )
    phone_number: Mapped[str] = mapped_column(
        String(32), nullable=False, index=True
    )
    user_feature_baselines: Mapped[dict[str, Any]] = mapped_column(
        JSONB, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
