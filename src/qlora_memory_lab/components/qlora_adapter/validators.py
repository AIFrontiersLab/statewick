"""Pre- and post-conditions for QLoRA Adapter.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from qlora_memory_lab.components.qlora_adapter.config import QloraAdapterConfig
from qlora_memory_lab.components.qlora_adapter.errors import QloraAdapterContractViolation
from qlora_memory_lab.components.qlora_adapter.models import QloraAdapterInput


def validate_input(ctx, config: QloraAdapterConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise QloraAdapterContractViolation(
            "too many candidates for qlora_adapter",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: QloraAdapterInput, config: QloraAdapterConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise QloraAdapterContractViolation("duplicate candidate ids after qlora_adapter")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise QloraAdapterContractViolation(
                "qlora_adapter introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise QloraAdapterContractViolation("qlora_adapter produced an unsorted ranking")
