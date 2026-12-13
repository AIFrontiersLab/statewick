"""Static configuration for the Baseline Controller component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BaselineControllerConfig:
    name: str = "baseline_controller"
    display_name: str = 'Baseline Controller'
    role: str = "enrich"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Executes standard full-parameter fine-tuning to establish a performance and memory baseline.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = BaselineControllerConfig()
