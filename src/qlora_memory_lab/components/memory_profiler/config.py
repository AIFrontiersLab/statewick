"""Static configuration for the Memory Profiler component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MemoryProfilerConfig:
    name: str = "memory_profiler"
    display_name: str = 'Memory Profiler'
    role: str = "enrich"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Captures peak VRAM usage and active memory allocation at each training step.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = MemoryProfilerConfig()
