from src.app.engines.decision.rules import Rule
from src.app.ports.ml_scorer import MLScorerPort
from src.app.shared.contracts import (
    FeatureSet,
    Decision,
    Verdict,
    DecisionContext,
)


class DecisionEngine:
    def __init__(
        self,
        rules: list[Rule],
        ml_scorer: MLScorerPort,
        allow_threshold: float,
        step_up_threshold: float,
    ):
        self._rules = rules
        self._ml_scorer = ml_scorer
        self._allow_threshold = allow_threshold
        self._step_up_threshold = step_up_threshold

    async def evaluate(self, features: FeatureSet) -> Decision:
        trust_score = await self._ml_scorer.score(features)
        ctx = DecisionContext(verdict=None, trust_score=trust_score)
        ctx = await self._apply_rules(ctx, features)
        return self._make_decision(ctx)

    async def _apply_rules(
        self, ctx: DecisionContext, features: FeatureSet
    ) -> DecisionContext:
        for rule in self._rules:
            if ctx.verdict is not None:
                break
            ctx = await rule(ctx, features)
        return ctx

    def _make_decision(self, ctx: DecisionContext) -> Decision:
        if ctx.verdict is not None:
            match ctx.verdict:
                case Verdict.STEP_UP:
                    ctx.trust_score = self._step_up_threshold
                case Verdict.DENY:
                    ctx.trust_score = 0.0
                case Verdict.ALLOW:
                    ctx.trust_score = self._allow_threshold
            return Decision(ctx.verdict, ctx.trust_score)

        verdict: Verdict
        match ctx.trust_score:
            case s if s >= self._allow_threshold:
                verdict = Verdict.ALLOW
            case s if s >= self._step_up_threshold:
                verdict = Verdict.STEP_UP
            case _:
                verdict = Verdict.DENY
        return Decision(verdict, ctx.trust_score)
