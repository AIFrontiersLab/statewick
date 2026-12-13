"""QLoRA Adapter service.

Role: ``ingest``. Validates, normalises, de-duplicates, and bounds the incoming candidate set.

Responsibility (from the architecture specification):
    Implements the winning architecture using 4-bit NormalFloat (NF4) quantization and Double Quantization.

The service specialises :class:`IngestStage` and wraps it with this
component's contract checks, metrics, and per-run report.
"""

from __future__ import annotations

from qlora_memory_lab.components.qlora_adapter.config import CONFIG, QloraAdapterConfig
from qlora_memory_lab.components.qlora_adapter.models import QloraAdapterInput, QloraAdapterReport
from qlora_memory_lab.components.qlora_adapter.validators import validate_input, validate_output
from qlora_memory_lab.stages.ingest import IngestStage

METRIC_PREFIX = "component_qlora_adapter"
RUNS = f"{METRIC_PREFIX}_runs_total"
CANDIDATES_OUT = f"{METRIC_PREFIX}_candidates_out"
REMOVED = f"{METRIC_PREFIX}_removed_total"


def record_metrics(metrics, report: QloraAdapterReport) -> None:
    if metrics is None:
        return
    metrics.inc(RUNS)
    metrics.observe(CANDIDATES_OUT, report.candidates_out)
    if report.removed:
        metrics.inc(REMOVED, len(report.removed))


class QloraAdapterService(IngestStage):
    def __init__(self, services, config: QloraAdapterConfig = CONFIG) -> None:
        super().__init__(config.name, services, description=config.responsibility)
        self.config = config

    def process(self, ctx) -> None:
        validate_input(ctx, self.config)
        before = QloraAdapterInput.from_context(ctx)
        super().process(ctx)
        if ctx.halted and not ctx.candidates:
            report = QloraAdapterReport.diff(self.name, before, [], halted=True)
        else:
            validate_output(ctx, before, self.config)
            report = QloraAdapterReport.diff(self.name, before, [c.doc_id for c in ctx.candidates])
        ctx.metadata.setdefault("reports", {})[self.name] = report.to_dict()
        record_metrics(self.services.metrics, report)

    def describe(self) -> dict:
        info = super().describe()
        info.update({"display_name": self.config.display_name, "interface": self.config.interface})
        return info
