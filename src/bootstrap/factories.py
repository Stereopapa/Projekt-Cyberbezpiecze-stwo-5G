from src.adapters.company_info.adapter import CompanyInfoDBAdapter
from src.adapters.event_store.local_pg import LocalEventStoreAdapter
from src.adapters.message_queue.local import LocalMessageQueueAdapter
from src.adapters.orange.camara import OrangeCamaraAdapter
from src.app.engines.decision_engine import DecisionEngine
from src.app.engines.feature_engine import FeatureEngine
from src.adapters.decision.local import LocalDecisionAdapter
from src.adapters.feature.local import LocalFeatureAdapter
from src.app.auth_orchestrator import AuthOrchestrator
from src.app.ports.company_info import CompanyInfoDBPort
from src.app.ports.event_store import EventStorePort
from src.app.ports.message_queue import MessageQueuePort
from src.bootstrap.secrets import get_settings


def make_event_store_local() -> LocalEventStoreAdapter:
    settings = get_settings()
    return LocalEventStoreAdapter(settings.event_store.url)


def make_company_info_local() -> CompanyInfoDBAdapter:
    settings = get_settings()
    return CompanyInfoDBAdapter(settings.company_info.url)


def make_queue(event_store: EventStorePort) -> MessageQueuePort:
    return LocalMessageQueueAdapter(event_store)


def make_orchestrator(
    queue: MessageQueuePort, company_info: CompanyInfoDBPort
) -> AuthOrchestrator:
    decision_engine = DecisionEngine()

    orange = OrangeCamaraAdapter()
    feature_engine = FeatureEngine(orange, company_info)

    decision = LocalDecisionAdapter(decision_engine)
    feature = LocalFeatureAdapter(feature_engine)

    return AuthOrchestrator(decision, feature, queue)
