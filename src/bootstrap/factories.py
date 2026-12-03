from src.adapters.orange_simulator.adapter import OrangeSimulatorAdapter
from src.adapters.event_store.local_pg import LocalEventStoreAdapter
from src.adapters.message_queue.local import LocalMessageQueueAdapter
from src.adapters.ml.orchestrator import MLOrchestrator
from src.adapters.orange.camara import OrangeCamaraAdapter
from src.app.engines.decision.engine import DecisionEngine
from src.app.engines.decision.rules import BlockRecentSimSwap
from src.app.engines.feature_engine import FeatureEngine
from src.adapters.decision.local import LocalDecisionAdapter
from src.adapters.feature.local import LocalFeatureAdapter
from src.app.auth_orchestrator import AuthOrchestrator
from src.app.ports.event_store import EventStorePort
from src.app.ports.message_queue import MessageQueuePort
from src.app.shared.constants import UNIX_HOUR
from src.bootstrap.secrets import get_settings
from src.adapters.auth.in_memory import InMemoryAPIKeyValidator


def make_event_store_local() -> LocalEventStoreAdapter:
    settings = get_settings()
    return LocalEventStoreAdapter(settings.event_store.url)


def make_queue(event_store: EventStorePort) -> MessageQueuePort:
    return LocalMessageQueueAdapter(event_store)


def make_decision_engine() -> DecisionEngine:

    return DecisionEngine(
        rules=[BlockRecentSimSwap(time_threshold=UNIX_HOUR * 24)],
        ml_scorer=MLOrchestrator(models=[]),
        allow_threshold=get_settings().trust_threshold_allow,
        step_up_threshold=get_settings().trust_threshold_step_up,
    )


def make_orchestrator(queue: MessageQueuePort) -> AuthOrchestrator:
    decision_engine = make_decision_engine()
    cfg = get_settings()
    orange = (
        OrangeSimulatorAdapter()
        if cfg.use_orange_mock
        else OrangeCamaraAdapter()
    )
    feature_engine = FeatureEngine(orange)

    decision = LocalDecisionAdapter(decision_engine)
    feature = LocalFeatureAdapter(feature_engine)

    return AuthOrchestrator(decision, feature, queue)


def make_api_key_validator() -> InMemoryAPIKeyValidator:
    return InMemoryAPIKeyValidator()
