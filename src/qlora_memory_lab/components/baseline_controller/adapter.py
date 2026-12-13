"""Port and registry adapter for Baseline Controller.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from qlora_memory_lab.components.baseline_controller.config import CONFIG
from qlora_memory_lab.components.baseline_controller.service import BaselineControllerService
from qlora_memory_lab.domain.models import PipelineContext

ROLE = CONFIG.role


class BaselineControllerPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> BaselineControllerService:
    return BaselineControllerService(services)
