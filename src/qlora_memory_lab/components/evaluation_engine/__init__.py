"""Evaluation Engine.

Computes downstream metrics (e.g., MMLU subset or custom task accuracy) for both approaches.
"""

from qlora_memory_lab.components.evaluation_engine.adapter import ROLE, build
from qlora_memory_lab.components.evaluation_engine.config import CONFIG, EvaluationEngineConfig
from qlora_memory_lab.components.evaluation_engine.errors import EvaluationEngineError
from qlora_memory_lab.components.evaluation_engine.service import EvaluationEngineService

__all__ = ["CONFIG", "ROLE", "build", "EvaluationEngineConfig", "EvaluationEngineError", "EvaluationEngineService"]
