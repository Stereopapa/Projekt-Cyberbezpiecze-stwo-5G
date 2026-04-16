from dataclasses import dataclass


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


@dataclass
class AuthEvent:
    user_id: int
    company_id: int
    decision: Decision
    feature_set: FeatureSet
