"""Pre- and post-conditions for Evaluation Engine.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from qlora_memory_lab.components.evaluation_engine.config import EvaluationEngineConfig
from qlora_memory_lab.components.evaluation_engine.errors import EvaluationEngineContractViolation
from qlora_memory_lab.components.evaluation_engine.models import EvaluationEngineInput


def validate_input(ctx, config: EvaluationEngineConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise EvaluationEngineContractViolation(
            "too many candidates for evaluation_engine",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: EvaluationEngineInput, config: EvaluationEngineConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise EvaluationEngineContractViolation("duplicate candidate ids after evaluation_engine")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise EvaluationEngineContractViolation(
                "evaluation_engine introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise EvaluationEngineContractViolation("evaluation_engine produced an unsorted ranking")
