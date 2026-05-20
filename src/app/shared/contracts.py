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
class AuthEvent:
    user_id: int
    company_id: int
    decision: Decision
    feature_set: FeatureSet


# Camara Adapter Responses
@dataclass
class CamaraAdapterSimSwapResponse:
    latest_sim_change: str | None
    supported: bool  # False on 422


@dataclass
class CamaraAdapterRoamingResponse:
    is_roaming: bool
    country_name: str | None  # None when not roaming
    last_status_time: str | None
    supported: bool


@dataclass
class CamaraAdapterDeviceSwapResponse:
    latest_device_change: str | None
    supported: bool


@dataclass
class CamaraAdapterLocationResponse:
    latitude: float | None
    longitude: float | None
    radius_m: float | None
    last_location_time: str | None
    supported: bool  # False on 404/503


@dataclass
class CamaraAdapterKycResponse:
    name_match: bool | None
    name_score: float | None
    email_match: bool | None
    postal_code_match: bool | None
    supported: bool


# Camara Kyc
@dataclass
class KycData:
    name: str | None = None
    email: str | None = None
    birthdate: str | None = None
    postal_code: str | None = None
    locality: str | None = None
