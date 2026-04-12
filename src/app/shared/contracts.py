from datetime import datetime
from dataclasses import dataclass


@dataclass
class AuthContext:
    phone_number: str


@dataclass
class Decision:
    res: str
    trust_score: float


@dataclass
class FeatureSet:
    """Cechy z CAMARA / symulatora używane przez silnik decyzji."""

    last_swap_date: datetime
    sim_swap_reported: bool
