"""Stage catalog for QLoRA Memory Lab.

Declares the default stage order and registers every built-in and component stage
with the plugin registry. Imports of stage classes are deferred so configuration
modules can read ``DEFAULT_STAGE_ORDER`` without import cycles.
"""

from __future__ import annotations

DEFAULT_STAGE_ORDER = [
    "qlora_adapter",
    "corpus_retrieval",
    "baseline_controller",
    "memory_profiler",
    "ranking_cache",
    "evaluation_engine",
    "graceful_fallback",
    "access_policy",
    "token_budget_governor",
    "answer_assembly",
]

BUILTINS = {
    "intake": "ingest",
    "corpus_retrieval": "retrieve",
    "relevance_scoring": "score",
    "access_policy": "policy",
    "graceful_fallback": "fallback",
    "answer_assembly": "answer",
}

COMPONENTS = [
    {"name": 'Baseline Controller', "slug": "baseline_controller", "role": "enrich", "origin": "spec"},
    {"name": 'QLoRA Adapter', "slug": "qlora_adapter", "role": "ingest", "origin": "spec"},
    {"name": 'Memory Profiler', "slug": "memory_profiler", "role": "enrich", "origin": "spec"},
    {"name": 'Evaluation Engine', "slug": "evaluation_engine", "role": "score", "origin": "spec"},
    {"name": 'Ranking Cache', "slug": "ranking_cache", "role": "cache", "origin": "padded"},
    {"name": 'Token Budget Governor', "slug": "token_budget_governor", "role": "budget", "origin": "padded"},
]


def register_all(registry) -> None:
    from qlora_memory_lab.components import COMPONENT_FACTORIES
    from qlora_memory_lab.stages import ROLE_CLASSES

    for name, role in BUILTINS.items():
        cls = ROLE_CLASSES[role]
        registry.register(name, role, lambda services, cls=cls, name=name: cls(name, services), source="builtin")
    for name, (role, factory) in COMPONENT_FACTORIES.items():
        registry.register(name, role, factory, source="component")
