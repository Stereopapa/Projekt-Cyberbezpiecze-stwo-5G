from dataclasses import dataclass
from datetime import datetime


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
    """Cechy z CAMARA / symulatora używane przez silnik decyzji."""

    last_swap_date: datetime
    sim_swap_reported: bool
    last_sim_swap_date: int


@dataclass
class AuthEvent:
    user_id: int
    company_id: int
    decision: Decision
    feature_set: FeatureSet
