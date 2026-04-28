from dataclasses import dataclass
from typing import Any


@dataclass
class AuthContext:
    phone_number: str
    company_id: int


@dataclass
class Decision:
    res: str
    trust_score: float


@dataclass
class FeatureSet:
    last_sim_swap_date: int
    user_feature_baselines: dict[str, Any] | None = None
    geolocation_info: dict[str, Any] | None = None


@dataclass
class AuthEvent:
    user_id: int
    company_id: int
    decision: Decision
    feature_set: FeatureSet
