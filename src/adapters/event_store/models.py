import enum
import time
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    ForeignKey,
    Integer,
    String,
    Float,
    JSON,
    SmallInteger,
    Enum,
    UUID,
    BigInteger,
)

from sqlalchemy.orm import Mapped, mapped_column
from src.adapters.event_store.base import Base
from src.app.shared.contracts import AuthEvent, Decision, FeatureSet


def _feature_set_to_storable(fs: FeatureSet) -> dict[str, Any]:
    return {
        "last_swap_date": fs.last_swap_date.isoformat(),
        "sim_swap_reported": fs.sim_swap_reported,
        "last_sim_swap_date": fs.last_sim_swap_date,
    }


def _feature_set_from_storable(data: dict[str, Any]) -> FeatureSet:
    raw_last = data["last_swap_date"]
    if isinstance(raw_last, str):
        last_swap = datetime.fromisoformat(raw_last.replace("Z", "+00:00"))
    else:
        last_swap = raw_last
    return FeatureSet(
        last_swap_date=last_swap,
        sim_swap_reported=data["sim_swap_reported"],
        last_sim_swap_date=data["last_sim_swap_date"],
    )


class LabelingMethod(enum.Enum):
    MANUAL = "manual"
    SYSTEM = "system"
    FALLBACK = "fallback"


class Event(Base):
    __tablename__ = "events"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        default=uuid.uuid4,
    )
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    company_id: Mapped[int] = mapped_column(Integer, nullable=False)
    timestamp: Mapped[int] = mapped_column(
        Integer, nullable=False, default=lambda: int(time.time())
    )
    features: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False)
    decision: Mapped[str] = mapped_column(String(10), nullable=False)
    trust_score: Mapped[float] = mapped_column(Float, nullable=False)

    @classmethod
    def from_domain(cls, event: AuthEvent) -> "Event":
        return cls(
            user_id=event.user_id,
            company_id=event.company_id,
            decision=event.decision.res,
            trust_score=event.decision.trust_score,
            features=_feature_set_to_storable(event.feature_set),
        )

    def to_domain(self) -> AuthEvent:
        return AuthEvent(
            user_id=self.user_id,
            company_id=self.company_id,
            decision=Decision(res=self.decision, trust_score=self.trust_score),
            feature_set=_feature_set_from_storable(self.features),
        )


class Label(Base):
    __tablename__ = "labels"
    id: Mapped[int] = mapped_column(
        BigInteger, primary_key=True, nullable=False, autoincrement=True
    )
    event_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("events.id"), nullable=False
    )
    label_value: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    labeling_method: Mapped[LabelingMethod] = mapped_column(
        Enum(LabelingMethod), nullable=False
    )
    created_at: Mapped[int] = mapped_column(
        Integer, default=lambda: int(time.time())
    )
