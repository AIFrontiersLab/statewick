# Components (C4 level 3)

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `qlora_adapter` (QLoRA Adapter) | `ingest` | yes | [component](../components/qlora_adapter.md) |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `baseline_controller` (Baseline Controller) | `enrich` | no | [component](../components/baseline_controller.md) |
| 4 | `memory_profiler` (Memory Profiler) | `enrich` | no | [component](../components/memory_profiler.md) |
| 5 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](../components/ranking_cache.md) |
| 6 | `evaluation_engine` (Evaluation Engine) | `score` | no | [component](../components/evaluation_engine.md) |
| 7 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 8 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 9 | `token_budget_governor` (Token Budget Governor) | `budget` | no | [component](../components/token_budget_governor.md) |
| 10 | `answer_assembly` (Answer Assembly) | `answer` | yes | built-in |

Each concept component follows the same internal layout so reviewers can navigate
any of them blind: `config.py`, `port.py`, `service.py`, `validators.py`, `models.py`,
`metrics.py`, `errors.py`, `adapter.py`.
