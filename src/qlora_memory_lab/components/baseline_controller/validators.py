"""Pre- and post-conditions for Baseline Controller.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from qlora_memory_lab.components.baseline_controller.config import BaselineControllerConfig
from qlora_memory_lab.components.baseline_controller.errors import BaselineControllerContractViolation
from qlora_memory_lab.components.baseline_controller.models import BaselineControllerInput


def validate_input(ctx, config: BaselineControllerConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise BaselineControllerContractViolation(
            "too many candidates for baseline_controller",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: BaselineControllerInput, config: BaselineControllerConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise BaselineControllerContractViolation("duplicate candidate ids after baseline_controller")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise BaselineControllerContractViolation(
                "baseline_controller introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise BaselineControllerContractViolation("baseline_controller produced an unsorted ranking")
