"""Errors raised by QLoRA Adapter. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from qlora_memory_lab.kernel.errors import StageError


class QloraAdapterError(StageError):
    code = "qlora_adapter_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("qlora_adapter", message, retryable=retryable, details=details)


class QloraAdapterContractViolation(QloraAdapterError):
    code = "qlora_adapter_contract_violation"
