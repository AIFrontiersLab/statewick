"""Errors raised by Evaluation Engine. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from qlora_memory_lab.kernel.errors import StageError


class EvaluationEngineError(StageError):
    code = "evaluation_engine_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("evaluation_engine", message, retryable=retryable, details=details)


class EvaluationEngineContractViolation(EvaluationEngineError):
    code = "evaluation_engine_contract_violation"
