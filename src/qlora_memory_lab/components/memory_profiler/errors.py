"""Errors raised by Memory Profiler. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from qlora_memory_lab.kernel.errors import StageError


class MemoryProfilerError(StageError):
    code = "memory_profiler_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("memory_profiler", message, retryable=retryable, details=details)


class MemoryProfilerContractViolation(MemoryProfilerError):
    code = "memory_profiler_contract_violation"
