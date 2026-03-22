from app.app.engines.decision_engine import DecisionEngine
from app.app.engines.feature_engine import FeatureEngine
from app.adapters.decision.local import LocalDecisionAdapter
from app.adapters.feature.local import LocalFeatureAdapter
from app.app.auth_orchestrator import AuthOrchestrator


async def make_orchestrator() -> AuthOrchestrator:
    decision_engine = DecisionEngine()
    feature_engine = FeatureEngine()

    decision = LocalDecisionAdapter(decision_engine)
    feature = LocalFeatureAdapter(feature_engine)

    return AuthOrchestrator(decision, feature)
