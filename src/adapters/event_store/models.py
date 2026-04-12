import enum
import time
from dataclasses import asdict
from typing import Any

from sqlalchemy import (
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    Integer,
    String,
    Text,
    Index,
    Float,
    JSON,
    SmallInteger,
    Enum,
)

from sqlalchemy.orm import Mapped, mapped_column
from src.adapters.event_store.base import Base
from src.app.shared.contracts import AuthEvent, Decision, FeatureSet


class Event(Base):
    __tablename__ = "events"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, nullable=False
    )
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    client_id: Mapped[int] = mapped_column(Integer, nullable=False)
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
            client_id=event.client_id,
            decision=event.decision.res,
            trust_score=event.decision.trust_score,
            features=asdict(event.feature_set),
        )

    def to_domain(self) -> AuthEvent:
        return AuthEvent(
            user_id=self.user_id,
            client_id=self.client_id,
            decision=Decision(res=self.decision, trust_score=self.trust_score),
            feature_set=FeatureSet(**self.features),
        )


class LabelingMethod(enum.Enum):
    MANUAL = "manual"
    SYSTEM = "system"
    FALLBACK = "fallback"


class Label(Base):
    __tablename__ = "labels"
    id: Mapped[int] = mapped_column(
        primary_key=True, nullable=False, autoincrement=True
    )
    event_id: Mapped[int] = mapped_column(
        ForeignKey("events.id"), nullable=False
    )
    label_value: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    labeling_method: Mapped[LabelingMethod] = mapped_column(
        Enum(LabelingMethod), nullable=False
    )
    created_at: Mapped[int] = mapped_column(
        Integer, default=lambda: int(time.time())
    )
