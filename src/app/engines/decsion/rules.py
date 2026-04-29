import time
from abc import ABC, abstractmethod

from src.app.shared.contracts import (
    DecisionContext,
    Decision,
    FeatureSet,
    Verdict,
)


class Rule(ABC):
    @abstractmethod
    async def __call__(
        self, ctx: DecisionContext, features: FeatureSet
    ) -> DecisionContext:
        pass


class BlockRecentSimSwap(Rule):
    def __init__(self, time_threshold: int):
        self._time_threshold = time_threshold

    async def __call__(
        self, ctx: DecisionContext, features: FeatureSet
    ) -> DecisionContext:
        if (
            int(time.time()) - self._time_threshold
            < features.last_sim_swap_date
        ):
            ctx.verdict = Verdict.DENY
        return ctx
