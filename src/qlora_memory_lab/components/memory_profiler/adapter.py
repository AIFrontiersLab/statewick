"""Port and registry adapter for Memory Profiler.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from qlora_memory_lab.components.memory_profiler.config import CONFIG
from qlora_memory_lab.components.memory_profiler.service import MemoryProfilerService
from qlora_memory_lab.domain.models import PipelineContext

ROLE = CONFIG.role


class MemoryProfilerPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> MemoryProfilerService:
    return MemoryProfilerService(services)
