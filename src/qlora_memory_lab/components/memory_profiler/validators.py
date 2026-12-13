"""Pre- and post-conditions for Memory Profiler.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from qlora_memory_lab.components.memory_profiler.config import MemoryProfilerConfig
from qlora_memory_lab.components.memory_profiler.errors import MemoryProfilerContractViolation
from qlora_memory_lab.components.memory_profiler.models import MemoryProfilerInput


def validate_input(ctx, config: MemoryProfilerConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise MemoryProfilerContractViolation(
            "too many candidates for memory_profiler",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: MemoryProfilerInput, config: MemoryProfilerConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise MemoryProfilerContractViolation("duplicate candidate ids after memory_profiler")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise MemoryProfilerContractViolation(
                "memory_profiler introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise MemoryProfilerContractViolation("memory_profiler produced an unsorted ranking")
