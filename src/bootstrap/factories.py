from src.adapters.orange.camara import OrangeCamaraAdapter
from src.app.engines.decision_engine import DecisionEngine
from src.app.engines.feature_engine import FeatureEngine
from src.adapters.decision.local import LocalDecisionAdapter
from src.adapters.feature.local import LocalFeatureAdapter
from src.app.auth_orchestrator import AuthOrchestrator
from src.adapters.auth.postgres import PostgresAPIKeyValidator


async def make_orchestrator() -> AuthOrchestrator:
    decision_engine = DecisionEngine()

    orange = OrangeCamaraAdapter()
    feature_engine = FeatureEngine(orange)

    decision = LocalDecisionAdapter(decision_engine)
    feature = LocalFeatureAdapter(feature_engine)

    return AuthOrchestrator(decision, feature)

def get_api_key_validator_service():
    return PostgresAPIKeyValidator()
