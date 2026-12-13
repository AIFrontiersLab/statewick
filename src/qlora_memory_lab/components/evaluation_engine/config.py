"""Static configuration for the Evaluation Engine component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EvaluationEngineConfig:
    name: str = "evaluation_engine"
    display_name: str = 'Evaluation Engine'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Computes downstream metrics (e.g., MMLU subset or custom task accuracy) for both approaches.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = EvaluationEngineConfig()
