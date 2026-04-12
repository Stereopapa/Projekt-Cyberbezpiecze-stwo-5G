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
    last_swape_date: int


@dataclass
class AuthEvent:
    user_id: int
    client_id: int
    decision: Decision
    feature_set: FeatureSet
