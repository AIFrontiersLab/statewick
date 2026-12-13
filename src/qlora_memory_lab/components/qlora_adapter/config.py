"""Static configuration for the QLoRA Adapter component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QloraAdapterConfig:
    name: str = "qlora_adapter"
    display_name: str = 'QLoRA Adapter'
    role: str = "ingest"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Implements the winning architecture using 4-bit NormalFloat (NF4) quantization and Double Quantization.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = True
    enforce_sorted_output: bool = False


CONFIG = QloraAdapterConfig()
