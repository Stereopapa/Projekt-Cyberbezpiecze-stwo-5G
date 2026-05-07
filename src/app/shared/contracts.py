from dataclasses import dataclass
from enum import Enum


@dataclass
class AuthContext:
    phone_number: str
    company_id: int


class Verdict(Enum):
    ALLOW = "Allow"
    DENY = "Deny"
    STEP_UP = "Step-Up"


@dataclass
class Decision:
    verdict: Verdict
    trust_score: float


@dataclass
class DecisionContext:
    verdict: Verdict | None
    trust_score: float


@dataclass
class FeatureSet:
    last_sim_swap_date: int


@dataclass
class AuthEvent:
    user_id: int
    company_id: int
    decision: Decision
    feature_set: FeatureSet
