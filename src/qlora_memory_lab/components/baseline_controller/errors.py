"""Errors raised by Baseline Controller. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from qlora_memory_lab.kernel.errors import StageError


class BaselineControllerError(StageError):
    code = "baseline_controller_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("baseline_controller", message, retryable=retryable, details=details)


class BaselineControllerContractViolation(BaselineControllerError):
    code = "baseline_controller_contract_violation"
