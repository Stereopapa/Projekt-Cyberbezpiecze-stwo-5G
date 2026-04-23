from src.adapters.orange_simulator.adapter import OrangeSimulatorAdapter
from src.adapters.orange.camara import OrangeCamaraAdapter
from src.app.engines.decision_engine import DecisionEngine
from src.app.engines.feature_engine import FeatureEngine
from src.adapters.decision.local import LocalDecisionAdapter
from src.adapters.feature.local import LocalFeatureAdapter
from src.app.auth_orchestrator import AuthOrchestrator
from src.bootstrap.secrets import settings


async def make_orchestrator() -> AuthOrchestrator:
    decision_engine = DecisionEngine()
    orange = (
        OrangeSimulatorAdapter()
        if settings.use_orange_mock
        else OrangeCamaraAdapter()
    )
    feature_engine = FeatureEngine(orange)

    decision = LocalDecisionAdapter(decision_engine)
    feature = LocalFeatureAdapter(feature_engine)

    return AuthOrchestrator(decision, feature)
