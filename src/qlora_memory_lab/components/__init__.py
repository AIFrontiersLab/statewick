"""Concept-specific components. Each one specialises a stage role with its own
configuration, validation, metrics, and errors."""

from qlora_memory_lab.components.baseline_controller import adapter as _baseline_controller
from qlora_memory_lab.components.evaluation_engine import adapter as _evaluation_engine
from qlora_memory_lab.components.memory_profiler import adapter as _memory_profiler
from qlora_memory_lab.components.qlora_adapter import adapter as _qlora_adapter
from qlora_memory_lab.components.ranking_cache import adapter as _ranking_cache
from qlora_memory_lab.components.token_budget_governor import adapter as _token_budget_governor

COMPONENT_FACTORIES = {
    "baseline_controller": (_baseline_controller.ROLE, _baseline_controller.build),
    "qlora_adapter": (_qlora_adapter.ROLE, _qlora_adapter.build),
    "memory_profiler": (_memory_profiler.ROLE, _memory_profiler.build),
    "evaluation_engine": (_evaluation_engine.ROLE, _evaluation_engine.build),
    "ranking_cache": (_ranking_cache.ROLE, _ranking_cache.build),
    "token_budget_governor": (_token_budget_governor.ROLE, _token_budget_governor.build),
}
