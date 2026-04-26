from src.adapters.event_store.local_pg import LocalEventStoreAdapter
from src.adapters.message_queue.local import LocalMessageQueueAdapter
from src.adapters.orange.camara import OrangeCamaraAdapter
from src.app.engines.decision_engine import DecisionEngine
from src.app.engines.feature_engine import FeatureEngine
from src.adapters.decision.local import LocalDecisionAdapter
from src.adapters.feature.local import LocalFeatureAdapter
from src.app.auth_orchestrator import AuthOrchestrator
from src.app.ports.event_store import EventStorePort
from src.app.ports.message_queue import MessageQueuePort
from src.bootstrap.secrets import get_settings
from src.adapters.auth.postgres import PostgresAPIKeyValidator


def make_event_store_local() -> LocalEventStoreAdapter:
    settings = get_settings()
    return LocalEventStoreAdapter(settings.event_store.url)


def make_queue(event_store: EventStorePort) -> MessageQueuePort:
    return LocalMessageQueueAdapter(event_store)


def make_orchestrator(queue: MessageQueuePort) -> AuthOrchestrator:
    decision_engine = DecisionEngine()

    orange = OrangeCamaraAdapter()
    feature_engine = FeatureEngine(orange)

    decision = LocalDecisionAdapter(decision_engine)
    feature = LocalFeatureAdapter(feature_engine)

    return AuthOrchestrator(decision, feature, queue)


def make_api_key_validator() -> PostgresAPIKeyValidator:
    settings = get_settings()
    return PostgresAPIKeyValidator(settings.event_store.url)
