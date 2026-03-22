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
class SimSwapResult:
    last_swape_date: datetime


@dataclass
class FeatureSet:
    last_swape_date: datetime
