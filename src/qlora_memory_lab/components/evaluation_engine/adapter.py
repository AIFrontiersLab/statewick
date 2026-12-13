"""Port and registry adapter for Evaluation Engine.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from qlora_memory_lab.components.evaluation_engine.config import CONFIG
from qlora_memory_lab.components.evaluation_engine.service import EvaluationEngineService
from qlora_memory_lab.domain.models import PipelineContext

ROLE = CONFIG.role


class EvaluationEnginePort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> EvaluationEngineService:
    return EvaluationEngineService(services)
