"""Port and registry adapter for QLoRA Adapter.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from qlora_memory_lab.components.qlora_adapter.config import CONFIG
from qlora_memory_lab.components.qlora_adapter.service import QloraAdapterService
from qlora_memory_lab.domain.models import PipelineContext

ROLE = CONFIG.role


class QloraAdapterPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> QloraAdapterService:
    return QloraAdapterService(services)
